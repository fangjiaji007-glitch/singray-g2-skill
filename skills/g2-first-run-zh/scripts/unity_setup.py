"""Inspect a Windows Unity workstation and guide the local user through setup."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import urllib.request


LOCK = json.loads(Path(__file__).with_name("unity.lock.json").read_text("utf-8"))
VERSION = LOCK["editor"]
CLI_URL = "https://public-cdn.cloud.unity3d.com/hub/prod/cli/1.1.0/unity-windows-x64.exe"
CLI_SHA256 = "7c744f5e1e2304a403f9138a75ef4367998876d806472d718de06275249bceab"
CLI_BYTES = 48868776


def checked_cli(work):
    """Use a pinned standalone CLI. Never replace an unexpected executable."""
    if sys.platform != "win32":
        raise ValueError("Use this installer in a local Windows x64 terminal.")
    path = work / "tools" / "unity-cli-1.1.0" / "unity.exe"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
            candidate = Path(tmp) / "unity.exe"
            with urllib.request.urlopen(CLI_URL, timeout=90) as response, candidate.open("xb") as dest:
                size = 0
                for block in iter(lambda: response.read(1024 * 1024), b""):
                    size += len(block)
                    if size > CLI_BYTES:
                        raise ValueError("Unexpected size from the Unity CLI download.")
                    dest.write(block)
            if size != CLI_BYTES or hashlib.sha256(candidate.read_bytes()).hexdigest() != CLI_SHA256:
                raise ValueError("The downloaded Unity CLI did not match the release SHA-256.")
            try:
                candidate.rename(path)  # On Windows an existing destination is never overwritten.
            except FileExistsError:
                pass  # Concurrent download: verify the winner below.
    if path.stat().st_size != CLI_BYTES or hashlib.sha256(path.read_bytes()).hexdigest() != CLI_SHA256:
        raise ValueError("Preserving an unknown Unity CLI at " + str(path) + ". Choose a fresh work directory.")
    return path


def query(cli, *args):
    run = subprocess.run([str(cli), *args, "--format", "json", "--non-interactive"],
                         stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
                         errors="replace", timeout=180)
    try:
        response = json.loads(run.stdout.lstrip("\ufeff"))
    except json.JSONDecodeError as error:
        raise ValueError("No Unity CLI JSON result for " + args[0] + ", exit " + str(run.returncode)) from error
    codes = [item.get("code", "UNKNOWN") for item in response.get("errors", [])]
    if run.returncode and not codes:
        codes.append("CLI_EXIT_" + str(run.returncode))
    return run.returncode, response.get("data") or {}, codes


def install_args(work):
    return ["install", VERSION, "--changeset", LOCK["revision"], "--module", "android",
            "--child-modules", "--download-directory", str(work / "editors"), "--no-wait"]


def open_window(work, action):
    """Run the first-party prompts on the user's Windows desktop, outside the agent's pipes."""
    if sys.platform != "win32" or action not in ("install", "login"):
        raise ValueError("A local Windows session and --install or --login are required.")
    checked_cli(work)
    state = work / "setup-sessions"
    state.mkdir(exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix=action + "-", dir=state))
    args = [sys.executable, "-B", str(Path(__file__).resolve()), "--work", str(work)]
    args += ["--install", "--interactive"] if action == "install" else ["--login"]
    env = dict(os.environ, G2_SETUP_FOREGROUND=run.name)
    env.pop("UNITY_NON_INTERACTIVE", None)
    proc = subprocess.Popen(args, cwd=str(work), env=env, creationflags=subprocess.CREATE_NEW_CONSOLE)
    return {"status": "window_started", "action": action, "pid": proc.pid, "needsUser": True,
            "receipt": str(run / "result.json")}


def finish_window(work, name, data, code):
    if not name or Path(name).name != name or not name.startswith(("install-", "login-")):
        return
    parent = work / "setup-sessions" / name
    if not parent.is_dir():
        return
    # Do not persist the terminal output, a login link or any account data.
    result = {"exit": code, "status": data.get("status"), "editorFound": data.get("editorFound"),
              "blockedBy": data.get("blockedBy"), "installerExit": data.get("installerExit"),
              "active": data.get("license", {}).get("active"), "signedIn": data.get("license", {}).get("signedIn")}
    temp = parent / "pending.json"
    with temp.open("x", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    temp.rename(parent / "result.json")


def installer_issue(pid):
    """Read only the installer process's error categories, never copy raw Hub logs."""
    if not os.environ.get("APPDATA"):
        return "INSTALL_FAILED"
    log = Path(os.environ["APPDATA"]) / "UnityHub/logs/cli-log.json"
    try:
        with log.open("rb") as stream:
            stream.seek(max(0, log.stat().st_size - 524288))
            for line in stream:
                try:
                    record = json.loads(line)
                except (ValueError, UnicodeError):
                    continue
                if not isinstance(record, dict) or record.get("pid") != pid or record.get("moduleName") != "InstallDriver":
                    continue
                message = str(record.get("msg", "")).lower()
                if "elevation prompt was cancelled or timed out" in message:
                    return "WINDOWS_ELEVATION_CANCELLED_OR_TIMEOUT"
    except OSError:
        pass
    return "INSTALL_FAILED"


def inspect_setup(work):
    """Download/verify the CLI and plan the install. No Editor or license changes."""
    work = Path(work).resolve()
    cli = checked_cli(work)
    editor = work / "editors" / VERSION / "Editor" / "Unity.exe"
    code, state, codes = query(cli, "license", "status")
    # Never include machine ID, entitlement identifiers or account details in receipts.
    license_state = {"active": state.get("active") is True, "signedIn": state.get("signedIn") is True,
                     "exit": code, "codes": codes}
    plan_code, plan, errors = query(cli, *install_args(work), "--dry-run")
    result = {"cli": str(cli), "cliSha256": CLI_SHA256, "editor": str(editor), "editorFound": editor.is_file(),
              "license": license_state, "plan": plan, "planExit": plan_code, "planErrors": errors}
    steps = []
    if not editor.is_file():
        steps.append("Review Android SDK/NDK terms and approve the installer in a local terminal (--install --interactive).")
    if not license_state["active"]:
        if license_state["signedIn"]:
            steps.append("Already signed in. In Unity Hub open Manage licenses > Add license. Confirm the applicable plan locally, then recheck license status.")
        else:
            steps.append("Use --login for your Unity ID or contact your license administrator. Recheck activation separately.")
    result.update(steps=steps, needsUser=bool(steps), status="needsUser" if steps else "readyForCheck")
    if license_state["signedIn"] and not license_state["active"]:
        result["blockedBy"] = "LICENSE_ACTIVATION_REQUIRED"
    if errors and not editor.is_file():
        result["status"] = "planFailed"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", required=True, type=Path, help="Dedicated setup folder outside the project")
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--login", action="store_true", help="Start Unity's local browser sign-in")
    actions.add_argument("--install", action="store_true", help="Check blockers; add --interactive for a real install")
    parser.add_argument("--interactive", action="store_true", help="Show Unity terms in this terminal for the user")
    parser.add_argument("--open-window", action="store_true", help="Open an interactive Windows console for the user")
    args = parser.parse_args()
    work = args.work.resolve()
    if args.interactive and not args.install:
        parser.error("--interactive requires --install")
    if args.open_window:
        if args.interactive or not (args.login or args.install):
            parser.error("Choose --install --open-window or --login --open-window")
        return open_window(work, "login" if args.login else "install"), 3
    if os.environ.get("G2_SETUP_FOREGROUND") and sys.platform == "win32":
        import ctypes
        ctypes.windll.kernel32.SetConsoleTitleW("G2 - Unity " + ("ID sign in" if args.login else VERSION + " Android setup"))
        print("G2 | Finish the prompts in this window or in the Unity browser page.", flush=True)
    if args.login or args.interactive:
        if not sys.stdin.isatty() or not sys.stdout.isatty():
            return {"status": "needsUser", "needsUser": True, "steps": ["Run this command in a local interactive terminal."]}, 3
    if args.login:
        cli = checked_cli(work)
        sign_in = subprocess.run([str(cli), "auth", "login"])
        if sign_in.returncode:
            return {"status": "needsUser", "blockedBy": "SIGN_IN_INCOMPLETE", "needsUser": True}, 3
    report = inspect_setup(work)
    if report["status"] == "planFailed":
        return report, 2
    if args.install and not report["editorFound"]:
        # This release includes Google Android SDK/NDK terms. A background caller
        # must stop before an installer can run or a UAC dialog can be displayed.
        if not args.interactive:
            report["blockedBy"] = "ANDROID_MODULE_EULA"
            return report, 3
        destination = Path(report["editor"]).parents[1]
        if destination.exists() and any(destination.iterdir()):
            raise ValueError("Existing partial install: inspect or choose another work directory. " + str(destination))
        with subprocess.Popen([report["cli"], *install_args(work), "--no-elevate"]) as installer:
            rc = installer.wait()
        if rc:
            issue = installer_issue(installer.pid)
            if issue == "WINDOWS_ELEVATION_CANCELLED_OR_TIMEOUT":
                report.update(status="needsUser", blockedBy=issue, installerExit=rc, needsUser=True,
                              steps=["Keep the download cache. Retry the same installation only when the user is ready to review Windows UAC."])
                return report, 3
            return {"status": "blocked", "blockedBy": issue, "installerExit": rc}, 2
        report = inspect_setup(work)
        if not report["editorFound"]:
            raise ValueError("Unity exited without the expected Editor. Check " + report["editor"])
    return report, 3 if (args.install or args.login) and report["needsUser"] else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        data, exit_code = main()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        data, exit_code = {"status": "blocked", "error": str(error)}, 2
    if os.environ.get("G2_SETUP_FOREGROUND") and "--work" in sys.argv:
        finish_window(Path(sys.argv[sys.argv.index("--work")+1]).resolve(), os.environ["G2_SETUP_FOREGROUND"], data, exit_code)
        if exit_code == 2 and sys.stdin.isatty():
            print("Unity setup did not finish. Return to the agent for recovery.")
            input("Press Enter to close this window.")
    else:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    sys.exit(exit_code)
