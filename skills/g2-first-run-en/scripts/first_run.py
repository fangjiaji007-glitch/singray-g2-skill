"""Prepare and build the public SiNGRAY G2 starter applications. Python 3.8+."""
import argparse
from contextlib import contextmanager
import tempfile
import re
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import zipfile

import unity_env as sdk

ROOT = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "release.json").read_text(encoding="utf-8"))
APPS = CATALOG["apps"]
PROBE_SCENE = "Assets/XRFoundation/SampleScenes/MRTK2/Scenes/MRTK2.unity"
PROBES = {"imu": "G2Imu", "rgb": "G2Rgb"}


def find_adb(explicit, editor):
    if explicit:
        return shutil.which(explicit)
    # Python 3.8 on Windows does not append PATHEXT for paths with directories.
    executable = "adb.exe" if sys.platform == "win32" else "adb"
    candidates = [os.environ.get("ADB_PATH"), shutil.which("adb")]
    for var in ("ANDROID_HOME", "ANDROID_SDK_ROOT"):
        if os.environ.get(var):
            candidates.append(str(Path(os.environ[var]) / "platform-tools" / executable))
    if os.environ.get("LOCALAPPDATA"):
        candidates.append(str(Path(os.environ["LOCALAPPDATA"]) / "Android/Sdk/platform-tools" / executable))
    candidates.append(str(editor.parent / "Data/PlaybackEngines/AndroidPlayer/SDK/platform-tools" / executable))
    for path in candidates:
        resolved = shutil.which(path) if path else None
        if resolved:
            return resolved
    return None


def doctor(args):
    editor = sdk.editor_path(args.editor)
    adb = find_adb(args.adb, editor)
    result = {"status": "diagnostics", "kit": CATALOG["version"], "os": platform.system(), "python": platform.python_version(),
              "git": shutil.which("git"), "git_lfs": False, "editor_path_found": editor.is_file(),
              "expected_editor": sdk.LOCK["editor"], "adb": adb, "targets": [], "device_verified": False}
    if result["git"]:
        result["git_lfs"] = subprocess.run(["git", "lfs", "version"], capture_output=True, timeout=15).returncode == 0
    if adb and args.devices:
        for line in sdk.execute([adb, "devices", "-l"], timeout=20).splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[1] in {"device", "offline", "unauthorized", "recovery", "bootloader"}:
                result["targets"].append({"serial": parts[0], "state": parts[1]})
    elif not adb and args.adb:
        raise ValueError("The selected adb executable does not exist")
    return result


def app_name(name):
    local = json.loads((ROOT / "language.json").read_text("utf-8"))
    return {"HelloFireworks": "fireworks", local["sample"]: "fireworks"}.get(name, name)


def recipe(name):
    files = {"scripts/unity/Editor/PilotBuild.cs": "Assets/Editor/G2PilotBuild.cs"}
    if name == "fireworks":
        scene = "Assets/G2Starter/G2Fireworks.unity"
        entry = "G2FireworksBuilder.BuildApk"
        files["assets/G2Fireworks.cs"] = "Assets/G2Starter/G2Fireworks.cs"
        files["assets/G2FireworksBuilder.cs"] = "Assets/G2Starter/Editor/G2FireworksBuilder.cs"
    else:
        scene, entry = PROBE_SCENE, "G2PilotBuild.Perform"
        filename = PROBES[name] + "Probe.cs"
        files["assets/" + filename] = "Assets/" + filename
    hashes = {dst: sdk.sha256_file(ROOT.parent / src) for src, dst in files.items()}
    return {"version": CATALOG["version"], "name": name, "sdk": sdk.LOCK["commit"],
            "scene": scene, "entry": entry, "files": files, "hashes": hashes, **APPS[name]}


def stage(source, work, app):
    """Publish the project only after all files were copied successfully."""
    project = work / app["name"]
    receipt = project / "G2-starter.json"
    if source == work or source in work.parents or ROOT.parent in work.parents or work == ROOT.parent:
        raise ValueError("Choose an independent work folder outside the SDK and skill")
    if project.exists():
        old = json.loads(receipt.read_text("utf-8")) if receipt.is_file() else {}
        # The setup helpers changed. Projects remain reusable only when
        # every build input, including all injected source hashes, still agrees.
        compatible = {"0.2.1", "0.2.2", "0.2.3", "0.3.0", "0.3.1", "0.4.0"}
        if app["version"] == "0.4.1" and isinstance(old, dict) and old.get("version") in compatible:
            old["version"] = app["version"]
        if old != app:
            raise ValueError("Unrecognized or different project. Select another work folder.")
        changed = [p for p, sha in app["hashes"].items()
                   if not (project / p).is_file() or sdk.sha256_file(project / p) != sha]
        if changed:
            raise ValueError("Preserving edited sources. Build the edited project explicitly: " + str(changed))
        return project
    with sdk.operation_lock(source):
        checks = sdk.source_check(source)
        if checks["errors"] or not checks["gitRefsFrozen"]:
            raise ValueError("Use unity_env.py prepare to restore and freeze SDK dependencies: " +
                             str(checks["errors"][:3]))
        with tempfile.TemporaryDirectory(dir=work, prefix=".stage-") as tmp:
            draft = Path(tmp) / "app"
            for name in ("Assets", "Packages", "ProjectSettings"):
                shutil.copytree(source / name, draft / name)
            for src, dst in app["files"].items():
                target = draft / dst
                if target.exists():
                    raise ValueError("Unexpected file in public SDK: " + dst)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT.parent / src, target)
                if sdk.sha256_file(target) != app["hashes"][dst]:
                    raise ValueError("Source changed while staging: " + dst)
            (draft / receipt.name).write_text(json.dumps(app, indent=2), encoding="utf-8")
            draft.rename(project)
    return project


@contextmanager
def tool_input(apk):
    """Windows aapt 34 fails with Illegal byte sequence for some Unicode paths."""
    apk = apk.resolve()
    if str(apk).isascii():
        yield apk
        return
    with tempfile.TemporaryDirectory(prefix="g2-verify-") as temp:
        alias = Path(temp) / "package.apk"
        try:
            os.link(apk, alias)
        except OSError:
            shutil.copyfile(apk, alias)
            if sdk.sha256_file(alias) != sdk.sha256_file(apk):
                raise ValueError("APK changed during verification")
        yield alias


def verify_apk(apk, app, android):
    content = {}
    with zipfile.ZipFile(apk) as archive:
        required = {"AndroidManifest.xml", "lib/arm64-v8a/libil2cpp.so",
                    "lib/arm64-v8a/libunity.so", "lib/arm64-v8a/libXvXRRenderPlugin.so"}
        if required - set(archive.namelist()) or archive.testzip():
            raise ValueError("Invalid APK structure or missing G2 ARM64 libraries")
        for filename in required:
            with archive.open(filename) as entry:
                prefix = entry.read(4)
            if not prefix or (filename.endswith(".so") and prefix != b"\x7fELF"):
                raise ValueError("Invalid Android file: " + filename)
        if app.get("name") == "fireworks":
            # Pinned Unity 2022.3 output, with unbundled scenes. Do not require
            # the default title for a customer's customized version.
            for member, marker in (("globalgamemanagers", app["scene"]), ("level0", "G2 Fireworks"),
                                   ("Managed/Metadata/global-metadata.dat", "G2Fireworks")):
                path = "assets/bin/Data/" + member
                if path not in archive.namelist():
                    raise ValueError("Expected a starter Unity asset at " + path)
                with archive.open(path) as stream:
                    data = stream.read(64 * 1024 * 1024)
                if marker.encode("utf-8") not in data:
                    raise ValueError("The expected fireworks content was not found in " + member)
                if member == "level0":
                    content["defaultGreetingPresent"] = b"Hello! World" in data
            content["scene"] = app["scene"]
            content["fireworksContentVerified"] = True
    tools = android.resolve() / "SDK/build-tools" / sdk.LOCK["buildTools"]
    aapt = tools / "aapt.exe"
    if not aapt.is_file():
        aapt = tools / "aapt2.exe"
    with tool_input(apk) as local:
        # Only pass a safe basename to the native tools, even if TEMP is non-ASCII.
        badging = sdk.execute([aapt, "dump", "badging", local.name], cwd=local.parent, timeout=90)
        manifest = sdk.execute([aapt, "dump", "permissions", local.name], cwd=local.parent, timeout=90)
        signed = sdk.execute([android.resolve() / "OpenJDK/bin/java.exe", "-jar", tools / "lib/apksigner.jar",
                              "verify", "--verbose", "--print-certs", local.name], cwd=local.parent, timeout=120)
    package = re.search(r"^package: name='([^']+)'", badging, re.M)
    activity = re.search(r"^launchable-activity: name='([^']+)'", badging, re.M)
    if not package or package.group(1) != app["package"]:
        raise ValueError("Unexpected Android package")
    for key in ("versionCode", "versionName", "compileSdkVersion"):
        parsed = re.search(r"^package: [^\r\n]*?\b" + key + r"='([^']+)'", badging, re.M)
        content[key] = parsed.group(1) if parsed else None
    if not activity or activity.group(1) != "top.xv.xrlib.launcher.XvARLauncher":
        raise ValueError("Unexpected G2 launcher activity")
    minimum = re.search(r"^(?:sdkVersion|minSdkVersion):'(\d+)'", badging, re.M)
    target = re.search(r"^targetSdkVersion:'(\d+)'", badging, re.M)
    abis = re.search(r"^native-code:\s*(.*)$", badging, re.M)
    if not minimum or int(minimum.group(1)) != sdk.LOCK["minSdk"] or not target or int(target.group(1)) != sdk.LOCK["sdkPlatform"]:
        raise ValueError("Android min/target API versions do not match the SDK lock")
    if not abis or abis.group(1).strip() != "'" + sdk.LOCK["abi"] + "'":
        raise ValueError("Expected only the ARM64 ABI")
    permissions = sorted(set(re.findall(r"^uses-permission(?:-sdk-\d+)?: name='([^']+)'", manifest, re.M)))
    signer = re.search(r"certificate SHA-256 digest:\s*([0-9a-fA-F]{64})", signed)
    if not signer:
        raise ValueError("Could not confirm the APK signer")
    return {"status": "apk_verified", "apkVerified": True, "apk": str(apk), "bytes": apk.stat().st_size,
            "sha256": sdk.sha256_file(apk), "signerSha256": signer.group(1),
            "androidDebugSigner": bool(re.search(r"certificate DN:.*CN=Android Debug\b", signed, re.I)),
            "signatureSchemes": re.findall(r"^Verified using (v[\d.]+) .*?: true", signed, re.M),
            "permissionNames": permissions, "permissionNameCount": len(permissions), **content,
            "package": package.group(1), "launcher": activity.group(1), "deviceTested": False,
            "minSdk": int(minimum.group(1)), "targetSdk": int(target.group(1)), "abi": sdk.LOCK["abi"]}


def build(project, editor, app, work):
    host = sdk.host_check(editor)
    if host["errors"]:
        raise ValueError(" / ".join(host["errors"]))
    runs = work / "runs"
    runs.mkdir(exist_ok=True)
    output = Path(tempfile.mkdtemp(dir=runs, prefix=app["name"] + "-"))
    apk, log = output / app["apk"], output / "Editor.log"
    env = dict(os.environ, G2_BUILD_SCENE=app["scene"], G2_BUILD_APK=str(apk))
    proc = subprocess.run([str(editor), "-batchmode", "-quit", "-buildTarget", "Android",
                           "-projectPath", str(project), "-executeMethod", app["entry"], "-logFile", str(log)],
                          env=env, timeout=3600, stdout=subprocess.DEVNULL)
    report = log.read_text("utf-8", errors="replace") if log.is_file() else ""
    if proc.returncode or "G2Pilot result=Succeeded errors=0" not in report or not apk.is_file():
        raise ValueError("Unity build not confirmed. Review " + str(log))
    result = verify_apk(apk, app, Path(host["androidModule"]))
    summary = re.search(r"^G2Pilot result=Succeeded errors=0 warnings=(\d+)", report, re.M)
    result.update(status="apk_verified", log=str(log), editor=host, entry=app["entry"], sdk=app["sdk"],
                  unityExit=proc.returncode, project=str(project), kit=CATALOG["version"],
                  buildWarnings=int(summary.group(1)) if summary else None,
                  missingScriptObjects=sorted(set(re.findall(r"Script attached to '([^']+)' in scene .*? is missing", report))))
    (output / "receipt.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


def run_task(args, app):
    work = args.work.resolve()
    if work == ROOT.parent or ROOT.parent in work.parents:
        raise ValueError("Choose a work folder outside the skill")
    work.mkdir(parents=True, exist_ok=True)
    source = args.project.resolve() if args.project else work / "sdk"
    acceptance = args.action == "qualify"
    if acceptance:
        import qualification
        baseline = qualification.load_reference(app)
    if not args.project and (acceptance or not (work / app["name"]).exists()):
        sdk.prepare(source)
    # Never build on top of an edited sample or a previous Gradle output for acceptance.
    project_work = Path(tempfile.mkdtemp(prefix="check-", dir=work)) if acceptance else work
    project = stage(source, project_work, app)
    result = {"status": "project_staged", "project": str(project), "entry": app["entry"],
              "sceneGeneratedOnBuild": app["name"] == "fireworks", "package": app["package"],
              "deviceTested": False, "apkVerified": False}
    if args.action == "stage":
        return result
    editor = sdk.editor_path(args.editor)
    installed = work / "editors" / sdk.LOCK["editor"] / "Editor/Unity.exe"
    if not args.editor and installed.is_file():
        editor = installed
    if not editor.is_file():
        if args.editor:
            raise ValueError("Unity Editor not found: " + str(editor))
        result["status"] = "needs_unity"
        if sys.platform == "win32":
            from unity_setup import inspect_setup
            result["setup"] = inspect_setup(work)
        return result
    result = build(project, editor, app, work)
    if acceptance:
        comparison = qualification.evaluate(baseline, app, project, result, result["unityExit"])
        output = Path(result["apk"]).parent / "environment.json"
        output.write_text(json.dumps(comparison, ensure_ascii=False, indent=2), encoding="utf-8")
        return {"status": comparison["status"], "comparison": str(output), "apk": result["apk"],
                "checks": comparison["checks"], "byteIdentical": comparison["byteIdentical"],
                "signerIdentical": comparison["signerIdentical"], "deviceTested": False}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    info = commands.add_parser("doctor")
    info.add_argument("--adb")
    info.add_argument("--editor")
    info.add_argument("--devices", action="store_true", help="Explicitly allow adb devices -l")
    for name in ("plan", "stage", "build", "verify", "reference", "qualify"):
        cmd = commands.add_parser(name)
        cmd.add_argument("sample", choices=["fireworks"] if name in {"reference","qualify"} else list(APPS), type=app_name)
        if name in {"stage", "build", "qualify"}:
            cmd.add_argument("--project", type=Path, help="Optional pristine SDK from unity_env.py prepare")
            cmd.add_argument("--work", type=Path, required=True)
        if name in {"build", "verify", "qualify"}:
            cmd.add_argument("--editor")
        if name == "verify":
            cmd.add_argument("--apk", type=Path, required=True)
    args = parser.parse_args()
    if args.action == "doctor":
        return doctor(args)
    app = recipe(args.sample)
    if args.action == "reference":
        import qualification
        return qualification.inspect_reference(app)
    if args.action == "plan":
        return {"status": "plan_only", **app}
    if args.action == "verify":
        android = sdk.editor_path(args.editor).parent / "Data/PlaybackEngines/AndroidPlayer"
        return verify_apk(args.apk.resolve(), app, android)
    with sdk.operation_lock(args.work):
        return run_task(args, app)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        result = main()
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit({"needs_unity": 3, "review_required": 2}.get(result["status"], 0))
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "blocked", "error": getattr(exc, "stderr", None) or str(exc)}, ensure_ascii=False))
        sys.exit(2)



