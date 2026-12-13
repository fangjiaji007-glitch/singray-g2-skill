"""Prepare an isolated, pinned G2 Unity SDK and check or run its Android builder."""
import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

BASE = Path(__file__).resolve().parent
LOCK = json.loads((BASE / "unity.lock.json").read_text("utf-8"))
CACHE = Path.cwd() / ".g2-work"
DEFAULT_PROJECT = CACHE / "build-project"
MANIFEST = "Packages/manifest.json"
RESOLUTION = "Packages/packages-lock.json"
PIN_FILES = (MANIFEST, RESOLUTION)
MARKER = ".git/g2-pilot-owner"


def execute(args, **kwargs):
    return subprocess.run([str(a) for a in args], check=True, capture_output=True,
                          encoding="utf-8", errors="replace", **kwargs).stdout.strip()


def git(project, *args, **kwargs):
    return execute(["git", "-C", project, *args], **kwargs)


def sha256_file(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024*1024), b""):
            h.update(block)
    return h.hexdigest()


def pinned_text(project, path):
    upstream = git(project, "show", LOCK["commit"] + ":" + path)
    doc = json.loads(upstream)
    for name, spec in LOCK["packages"].items():
        if spec["source"] != "git":
            continue
        exact = spec["version"].rsplit("#", 1)[0] + "#" + spec["hash"]
        if path == MANIFEST:
            doc["dependencies"][name] = exact
        else:
            doc["dependencies"][name]["version"] = exact
    return json.dumps(doc, ensure_ascii=False, indent=2) + "\n"


def source_check(project):
    errors = []
    profiles = {}
    head = git(project, "rev-parse", "HEAD")
    if head != LOCK["commit"]:
        raise ValueError("wrong SDK commit: " + head)
    for name, expected in LOCK["files"].items():
        path = project / name
        data = path.read_bytes().replace(b"\r\n", b"\n") if path.is_file() else b""
        if hashlib.sha256(data).hexdigest() == expected:
            profiles[name] = "upstream"
        elif name in PIN_FILES and data == pinned_text(project, name).encode("utf-8"):
            profiles[name] = "pinned"
        else:
            errors.append("changed or missing: " + name)
    for name, spec in LOCK["lfs"].items():
        path = project / name
        if not path.is_file() or path.stat().st_size != spec["bytes"] or sha256_file(path) != spec["sha256"]:
            errors.append("restore the matching Git LFS object: " + name)
    for path in LOCK["scenes"].values():
        if not (project / path).is_file():
            errors.append("missing scene: " + path)
    changed = set(git(project, "diff", "--no-renames", "--name-only", "-z", "HEAD").split("\0")) - {""}
    errors.extend("tracked source changed: " + name for name in sorted(changed - set(LOCK["files"])))
    # Unity imports these directories regardless of Git ignore rules. An ignored
    # embedded UPM package can otherwise replace an explicitly pinned dependency.
    untracked = git(project, "ls-files", "--others", "-z", "--", "Assets", "Packages", "ProjectSettings")
    errors.extend("untracked project input: " + name for name in untracked.split("\0") if name)
    pinned = all(profiles.get(name) == "pinned" for name in PIN_FILES)
    if len({profiles.get(name) for name in PIN_FILES}) > 1:
        errors.append("manifest and package lock must use the same dependency profile")
    return {"project": str(project), "commit": head, "gitRefsFrozen": pinned,
            "lfsObjects": len(LOCK["lfs"]), "resolvedPackages": len(LOCK["packages"]), "errors": errors}


@contextmanager
def operation_lock(path):
    # Native advisory locks release on process exit. Keep the small lock file so
    # a waiting process never locks a second inode for the same target.
    key = hashlib.sha256(os.path.normcase(str(path.resolve())).encode("utf-8")).hexdigest()
    directory = Path(tempfile.gettempdir()) / "g2-pilot-locks"
    directory.mkdir(exist_ok=True)
    with (directory / key).open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            if handle.tell() == 0:
                handle.write(b"\0")
                handle.flush()
            handle.seek(0)
            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as exc:
                raise ValueError("another pilot operation is using " + str(path)) from exc
        else:
            import fcntl
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise ValueError("another pilot operation is using " + str(path)) from exc
        yield


def prepare(project):
    with operation_lock(project):
        return prepare_locked(project)


def prepare_locked(project):
    marker = project / MARKER
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0")
    if not marker.is_file():
        if project.exists() and any(project.iterdir()):
            raise ValueError("choose an empty directory or a previously prepared pilot checkout")
        project.mkdir(parents=True, exist_ok=True)
        git(project, "init", "--quiet")
        marker.write_text(LOCK["repository"], encoding="utf-8")
    if marker.read_text("utf-8") != LOCK["repository"]:
        raise ValueError("unexpected project marker")
    remotes = git(project, "remote").splitlines()
    if "origin" not in remotes:
        git(project, "remote", "add", "origin", LOCK["repository"])
    if git(project, "remote", "get-url", "origin") != LOCK["repository"]:
        raise ValueError("unexpected origin; use a fresh pilot directory")
    has_head = subprocess.run(["git", "-C", str(project), "rev-parse", "--verify", "HEAD"], capture_output=True).returncode == 0
    if not has_head:
        git(project, "config", "core.autocrlf", "false")
        git(project, "lfs", "install", "--local")
        git(project, "fetch", "--depth=1", "origin", LOCK["commit"], env=env, timeout=600)
        git(project, "-c", "advice.detachedHead=false", "checkout", "--detach", LOCK["commit"], env=env)
    elif git(project, "rev-parse", "HEAD") != LOCK["commit"]:
        raise ValueError("different existing checkout; choose another directory")
    git(project, "lfs", "pull", "origin", timeout=900)
    # Each accepted file has either its upstream bytes or the exact generated pin.
    # Safely resume if the previous invocation stopped between the two replacements.
    pending = []
    for name in PIN_FILES:
        path = project / name
        current = path.read_bytes().replace(b"\r\n", b"\n")
        frozen = pinned_text(project, name).encode("utf-8")
        if current == frozen:
            continue
        if hashlib.sha256(current).hexdigest() != LOCK["files"][name]:
            raise ValueError("preserving unexpected local edits: " + name)
        pending.append((path, frozen))
    for path, frozen in pending:
        with tempfile.NamedTemporaryFile(dir=str(path.parent), delete=False) as tmp:
            tmp.write(frozen)
        try:
            os.replace(tmp.name, path)
        finally:
            if os.path.exists(tmp.name):
                os.unlink(tmp.name)
    return source_check(project)


def editor_path(value):
    if value:
        return Path(value).resolve()
    if os.environ.get("G2_UNITY_EDITOR"):
        return Path(os.environ["G2_UNITY_EDITOR"]).resolve()
    default = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Unity/Hub/Editor" / LOCK["editor"] / "Editor/Unity.exe"
    if sys.platform != "win32" or default.is_file():
        return default
    # Standalone NSIS installs are not always registered with Unity Hub. Read
    # only the installed version's machine entry. Never run its uninstall command.
    import winreg
    subkey = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\Unity " + LOCK["editor"]
    for view in (winreg.KEY_WOW64_64KEY, winreg.KEY_WOW64_32KEY):
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, subkey, 0, winreg.KEY_READ | view) as key:
                value = winreg.QueryValueEx(key, "UninstallString")[0].strip().strip('"')
                path = Path(value)
                if path.is_absolute() and path.name.lower() == "uninstall.exe":
                    editor = path.with_name("Unity.exe")
                    if editor.is_file() and (editor.parent / "Data/Managed/UnityEditor.dll").is_file():
                        return editor
        except OSError:
            continue
    return default


def host_check(editor):
    hint = "Install the pinned Editor and Android child modules via Unity Hub or unity_setup.py. Use --editor for a custom install."
    if not editor.is_file():
        return {"editor": str(editor), "errors": ["Unity Editor not found. " + hint]}
    errors = []
    version = execute([editor, "-version"], timeout=60)
    if LOCK["editor"] not in version.split():
        errors.append("wrong editor version: " + version)
    android = editor.parent / "Data/PlaybackEngines/AndroidPlayer"
    paths = {
        "OpenJDK runtime": "OpenJDK/bin/java.exe", "NDK compiler": "NDK/toolchains/llvm/prebuilt/windows-x86_64/bin/clang++.exe",
        "Android 34 platform": "SDK/platforms/android-34/android.jar",
        "Android 35 platform": "SDK/platforms/android-35/android.jar", "SDK platform tools": "SDK/platform-tools/adb.exe",
        "Android build tools": "SDK/build-tools/34.0.0/aapt2.exe",
        "Bundled Gradle launcher": "Tools/gradle/lib/gradle-launcher-7.5.1.jar",
        "Unity Android editor extension": "UnityEditor.Android.Extensions.dll",
        "APK signature verifier": "SDK/build-tools/34.0.0/lib/apksigner.jar",
    }
    for label, relative in paths.items():
        if not (android / relative).is_file():
            errors.append("missing " + label + ": " + str(android / relative))
    warnings = []
    for relative, line in [("NDK/source.properties", "Pkg.Revision="+LOCK["ndk"]),
                           ("SDK/platform-tools/source.properties", "Pkg.Revision="+LOCK["platformTools"]),
                           ("OpenJDK/release", 'JAVA_VERSION="'+LOCK["jdk"]+'"')]:
        path = android / relative
        values = path.read_text("utf-8", errors="replace").replace(" ", "").splitlines() if path.is_file() else []
        if line not in values:
            issue = "expected " + line + " in " + str(path)
            if relative.startswith("SDK/platform-tools/"):
                warnings.append(issue)
            else:
                errors.append(issue)
    return {"editor": str(editor), "reportedVersion": version, "androidModule": str(android), "errors": errors, "warnings": warnings}


def provision(args):
    unity = args.cli or os.environ.get("G2_UNITY_CLI") or shutil.which("unity")
    if not unity:
        raise ValueError("Unity CLI not found. Install the official Unity CLI or pass --cli <unity.exe>.")
    command = [unity, "install", LOCK["editor"], "--changeset", LOCK["revision"], "--module", "android", "--child-modules"]
    if args.install:
        command += ["--download-directory", str(args.destination.resolve()), "--no-elevate"]
        if args.non_interactive:
            command.append("--non-interactive")
        subprocess.run(command, check=True)
        return {"operation": "install", "editor": LOCK["editor"], "destination": str(args.destination.resolve()), "result": "installer_finished_run_check"}
    rendered = execute(command + ["--dry-run", "--format", "json"], timeout=180)
    return {"operation": "dry-run", "plan": json.loads(rendered)}


def build(project, editor, scene, output):
    marker = project / MARKER
    if not marker.is_file() or marker.read_text("utf-8") != LOCK["repository"]:
        raise ValueError("build requires a separate checkout produced by prepare")
    with operation_lock(project), operation_lock(output):
        return build_locked(project, editor, scene, output)


def build_locked(project, editor, scene, output):
    source = source_check(project)
    host = host_check(editor)
    blockers = source["errors"] + host["errors"]
    if not source["gitRefsFrozen"]:
        blockers.append("run prepare to freeze the Git dependency")
    if blockers:
        return {"status": "blocked", "errors": blockers}
    output = output.resolve()
    if output.suffix.lower() != ".apk" or output.exists() or project in output.parents:
        raise ValueError("choose a new .apk output outside the Unity checkout")
    output.parent.mkdir(parents=True, exist_ok=True)
    injection = project / "Assets/Editor/G2PilotBuild.cs"
    if injection.exists() or injection.with_suffix(".cs.meta").exists():
        raise ValueError("preserving existing editor script: " + str(injection))
    editor_dir_existed = injection.parent.exists()
    folder_meta = injection.parent.with_suffix(".meta")
    folder_meta_existed = folder_meta.exists()
    injection.parent.mkdir(exist_ok=True)
    source_script = BASE / "unity/Editor/PilotBuild.cs"
    owned_script = False
    try:
        with injection.open("xb") as dest:
            owned_script = True
            dest.write(source_script.read_bytes())
        with tempfile.NamedTemporaryFile(dir=output.parent, prefix=output.stem + "-", suffix=".log", delete=False) as logfile:
            log = Path(logfile.name)
        with tempfile.TemporaryDirectory(dir=output.parent, prefix=".g2-build-") as staging:
            candidate = Path(staging) / output.name
            env = dict(os.environ, G2_BUILD_SCENE=LOCK["scenes"][scene], G2_BUILD_APK=str(candidate))
            args = [str(editor), "-batchmode", "-quit", "-nographics", "-buildTarget", "Android",
                    "-projectPath", str(project), "-executeMethod", "G2PilotBuild.Perform", "-logFile", str(log)]
            try:
                process = subprocess.run(args, env=env, timeout=3600)
            except (OSError, subprocess.TimeoutExpired) as exc:
                return {"status": "failed", "log": str(log), "errors": [str(exc)]}
            if process.returncode or not candidate.is_file() or not zipfile.is_zipfile(candidate):
                return {"status": "failed", "exit": process.returncode, "log": str(log),
                        "errors": ["Unity did not produce a successful Android APK"]}
            with zipfile.ZipFile(candidate) as package:
                if not {"AndroidManifest.xml", "lib/arm64-v8a/libil2cpp.so"}.issubset(package.namelist()):
                    return {"status": "failed", "log": str(log), "errors": ["APK lacks the Android manifest or ARM64 IL2CPP runtime"]}
            if output.exists():
                raise ValueError("preserving existing output: " + str(output))
            # Windows rename is atomic and refuses a concurrently created destination.
            # On POSIX, link provides the same no-clobber publication on this filesystem.
            if os.name == "nt":
                candidate.rename(output)
            else:
                os.link(candidate, output)
            return {"status": "built", "scene": scene, "apk": str(output), "log": str(log), "sha256": sha256_file(output)}
    finally:
        if owned_script and injection.is_file() and injection.read_bytes() == source_script.read_bytes():
            injection.unlink()
            meta = injection.with_suffix(".cs.meta")
            if meta.exists():
                meta.unlink()
        if owned_script and not editor_dir_existed and injection.parent.is_dir() and not any(injection.parent.iterdir()):
            injection.parent.rmdir()
            if not folder_meta_existed and folder_meta.exists():
                folder_meta.unlink()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    for name in ("prepare", "check", "build", "provision"):
        s = sub.add_parser(name)
        if name != "provision":
            s.add_argument("--project", type=Path, default=DEFAULT_PROJECT)
        if name in ("check", "build"):
            s.add_argument("--editor", help="exact path to Unity Editor/Unity.exe")
        if name == "check":
            s.add_argument("--source-only", action="store_true")
        if name == "build":
            s.add_argument("--scene", choices=list(LOCK["scenes"]), default="hub")
            s.add_argument("--out", type=Path, required=True)
        if name == "provision":
            s.add_argument("--cli", help="path to the official Unity CLI (not Unity Editor)")
            s.add_argument("--destination", type=Path, default=CACHE/"editor-install", help="isolated install directory")
            s.add_argument("--non-interactive", action="store_true", help="return when the installer needs input")
            s.add_argument("--install", action="store_true", help="install selected Editor and Android child modules; default is a dry run")
    a = p.parse_args()
    if a.action == "provision":
        return provision(a)
    project = a.project.resolve()
    if a.action == "prepare":
        return prepare(project)
    if a.action == "build":
        return build(project, editor_path(a.editor), a.scene, a.out)
    result = source_check(project)
    if not a.source_only:
        host = host_check(editor_path(a.editor))
        result["host"] = host
        result["errors"] = result["errors"] + host["errors"]
    return result


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        result = main()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(2 if result.get("errors") else 0)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        detail = getattr(exc, "stderr", None) or str(exc)
        print(json.dumps({"errors": [detail]}, ensure_ascii=False, indent=2))
        sys.exit(2)
