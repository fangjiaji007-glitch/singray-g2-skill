"""Rebuild a fireworks variant in a qualified Windows project. No device operations."""
import argparse
import json
import math
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import zipfile

import first_run as kit
import qualification as q
import unity_env as sdk


SOURCE = "Assets/G2Starter/G2Fireworks.cs"
OUTPUT = "G2CustomFireworks.apk"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def parameters(title, seconds, colors):
    require(re.fullmatch(r"[ -~]{1,32}", title) and title.strip(),
            "Use a nonblank title of 1-32 printable ASCII characters.")
    seconds = float(seconds)
    require(math.isfinite(seconds) and 5 <= seconds <= 300, "Use 5-300 seconds including the fade.")
    values = [c.strip().upper() for c in colors.split(",")]
    require(all(re.fullmatch(r"#[0-9A-F]{6}", c) for c in values), "Use comma-separated #RRGGBB colors.")
    return {"title": title, "seconds": seconds, "colors": values}


def marker(config):
    return "G2_CUSTOM seconds={:.9g} colors={}".format(config["seconds"], ",".join(config["colors"]))


def customize(source, config):
    """Change only the shipped runtime script. Keep timing relative to device readiness."""
    text = source.decode("utf-8")
    rows = []
    for color in config["colors"]:
        channels = ["{}f / 255f".format(n) for n in bytes.fromhex(color[1:])]
        rows.append("new Color(" + ", ".join(channels) + ")")
    left = text.index("static readonly Color[] Palette = {")
    right = text.index("};", left)
    edits = [
        (text[left:right], "static readonly Color[] Palette = {\n        " + ",\n        ".join(rows) + "\n    "),
        ("i % 5 == 0 ? Color.Lerp(tint, Color.white, .8f) : tint", "tint"),
        ("new Color(1f, .96f, .85f, fade", "new Color(Palette[0].r, Palette[0].g, Palette[0].b, fade"),
        ("DurationSeconds = 20f;", "DurationSeconds = {:.9g}f;".format(config["seconds"])),
        ('"WAIT timeout=30"', '"WAIT timeout=30 ' + marker(config) + '"'),
        ('Title = "Hello! World";', 'Title = ' + json.dumps(config["title"]) + ';'),
    ]
    for old, new in edits:
        require(text.count(old) == 1, "Unexpected fireworks template. Restore the pinned sample.")
        text = text.replace(old, new)
    return text.encode("utf-8")


def write_record(path, data):
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")


def replace(path, data):
    with tempfile.NamedTemporaryFile(dir=str(path.parent), delete=False) as tmp:
        tmp.write(data)
    os.replace(tmp.name, path)


def check_content(apk, config):
    """Check the serialized TextMesh title and a runtime log literal inside IL2CPP metadata."""
    title = config["title"].encode("ascii")
    with zipfile.ZipFile(apk) as z:
        scene = z.read("assets/bin/Data/level0")
        metadata = z.read("assets/bin/Data/Managed/Metadata/global-metadata.dat")
    require(struct.pack("<I", len(title)) + title in scene, "Custom title missing from level0.")
    if title != b"Hello! World":
        require(struct.pack("<I", 12) + b"Hello! World" not in scene, "The default title remains in level0.")
    require(marker(config).encode("ascii") in metadata, "Custom duration/color marker missing from IL2CPP.")


def preserve_proof(path, project, app, default, guid):
    """Archive the original Gradle evidence before Unity regenerates its intermediates."""
    proof = path.with_name("default-evidence.json")
    require(proof.resolve() == proof, "Refusing a redirected proof file.")
    fixed = {"sha256": default["sha256"], "buildGuid": guid,
             "receiptSha256": sdk.sha256_file(path),
             "environmentSha256": sdk.sha256_file(path.with_name("environment.json")),
             "logSha256": sdk.sha256_file(path.with_name("Editor.log"))}
    if proof.exists():
        saved = q.read_json(proof)
        require(saved.get("baseline") == fixed and saved.get("gradleSha256") == fixed["sha256"]
                and "build-guid=" + guid in saved.get("bootConfig", "").splitlines()
                and saved.get("metadata", {}).get("applicationId") == app["package"],
                "Saved default evidence no longer matches. Run qualify again.")
    else:
        require(q.build_evidence(project, app, default, default["unityExit"], guid),
                "Default APK, log or Gradle evidence disagrees. Run qualify again.")
        gradle = project / q.GRADLE
        release = gradle / "launcher/build/outputs/apk/release"
        metadata = q.read_json(release / "output-metadata.json")
        require(metadata["applicationId"] == app["package"], "Unexpected Gradle package.")
        boot = (gradle / "unityLibrary/src/main/assets/bin/Data/boot.config").read_text("utf-8")
        write_record(proof, {"baseline": fixed, "gradleSha256": sdk.sha256_file(release / "launcher-release.apk"),
                             "metadata": metadata, "bootConfig": boot})
    return proof


def baseline(work, path, app, editor_override):
    """Only touch the project belonging to this successful qualify invocation."""
    require(path.parent.parent == work / "runs" and path.name == "receipt.json",
            "Select the original receipt.json under this work folder's runs directory.")
    default = q.read_json(path)
    env = q.read_json(path.with_name("environment.json"))
    project = Path(default["project"]).resolve(strict=True)
    apk = Path(default["apk"]).resolve(strict=True)
    require(project.parent.parent == work and project.parent.name.startswith("check-")
            and project.name == "fireworks" and apk == path.with_name(app["apk"])
            and Path(default["log"]).resolve() == path.with_name("Editor.log"),
            "The receipt does not match a local qualification run.")
    require(env["status"] == "environment_verified" and default["status"] == "apk_verified"
            and default["unityExit"] == 0 and default["entry"] == app["entry"]
            and all(env["checks"].get(k) is True for k in
                    ("build", "inputs", "signature", "identity", "scene", "permissions", "native")),
            "Run qualify fireworks successfully before modifying the sample.")
    pinned = q.load_reference(app)
    staged = q.read_json(project / "G2-starter.json")
    require(staged["version"] == default["kit"] == env["kit"] and env["kit"] in ("0.3.1", "0.4.0", app["version"])
            and dict(staged, version=app["version"]) == app and env["sdk"] == default["sdk"] == app["sdk"]
            and env["reference"]["sha256"] == pinned["sha256"] and env["editor"] == sdk.LOCK["editor"],
            "The qualified project and this kit do not share the same build inputs.")
    for rel in (*app["hashes"], *pinned["projectHashes"], app["scene"]):
        item = project / rel
        require(item.is_file() and item.resolve() == item, "Missing or redirected project input: " + rel)
    require(all(sdk.sha256_file(project / k) == v for k, v in app["hashes"].items())
            and all(q.normalized_sha(project / k) == v for k, v in pinned["projectHashes"].items()),
            "Existing user changes detected. Preserve this project and use a new qualification.")
    editor = Path(editor_override or default["editor"]["editor"]).resolve(strict=True)
    require(editor.name.lower() == "unity.exe" and (editor.parent / "Data/Managed/UnityEditor.dll").is_file(),
            "Select the qualified Unity Editor executable.")
    checked = kit.verify_apk(apk, app, editor.parent / "Data/PlaybackEngines/AndroidPlayer")
    guid, native, _ = q.apk_facts(apk)
    require(checked["defaultGreetingPresent"] and checked["signatureSchemes"]
            and checked["sha256"] == default["sha256"] == env["rebuilt"]["sha256"]
            and checked["signerSha256"] == default["signerSha256"] == env["rebuilt"]["signerSha256"]
            and all(checked[k] == pinned[k] for k in q.IDENTITY)
            and checked["permissionNames"] == pinned["permissionNames"]
            and guid == env["rebuiltGuid"] and native == pinned["native"],
            "Original APK no longer matches its qualification.")
    proof = preserve_proof(path, project, app, default, guid)
    return project, editor, default, proof


def build_variant(work, path, app, config, editor_override):
    project, editor, default, proof = baseline(work, path, app, editor_override)
    source, scene = project / SOURCE, project / app["scene"]
    backup = proof.parent / "default-sources"
    require(backup.resolve() == backup, "Refusing a redirected backup folder.")
    backup.mkdir(exist_ok=True)
    for original in (source, scene):
        target = backup / original.name
        require(target.resolve() == target, "Refusing a redirected backup file.")
        if not target.exists():
            with target.open("xb") as f:
                f.write(original.read_bytes())
        require(target.read_bytes() == original.read_bytes(), "Original differs from backup: " + str(target))
    changed = customize(source.read_bytes(), config)
    variant = dict(app, apk=OUTPUT)
    try:
        replace(source, changed)
        result = kit.build(project, editor, variant, work)
        out = Path(result["apk"]).parent
        require(source.read_bytes() == changed, "Source changed during compilation.")
        (out / source.name).write_bytes(changed)
        (out / scene.name).write_bytes(scene.read_bytes())
    finally:
        if source.read_bytes() == changed:
            replace(source, (backup / source.name).read_bytes())
        replace(scene, (backup / scene.name).read_bytes())
    apk = Path(result["apk"])
    guid, _, _ = q.apk_facts(apk)
    require(q.build_evidence(project, variant, result, result["unityExit"], guid)
            and result["apkVerified"] and result["signatureSchemes"] and result["signerSha256"]
            and result["package"] == app["package"] and result["sha256"] != default["sha256"]
            and sdk.sha256_file(Path(default["apk"])) == default["sha256"]
            and sdk.sha256_file(source) == app["hashes"][SOURCE], "Custom build evidence did not verify.")
    check_content(apk, config)
    summary = dict(status="custom_apk_verified", config=config, fadeSeconds=1.6, kit=app["version"],
                   apk=str(apk), sha256=result["sha256"], package=result["package"], buildGuid=guid,
                   source=str(out / source.name), sourceSha256=sdk.sha256_file(out / source.name),
                   receipt=str(out / "receipt.json"), defaultReceipt=str(path), defaultEvidence=str(proof),
                   defaultSha256=default["sha256"], signerSha256=result["signerSha256"],
                   sameSigner=result["signerSha256"] == default["signerSha256"],
                   signatureSchemes=result["signatureSchemes"], customReceipt=str(out / "custom.json"),
                   titleInScene=True, configMarkerInMetadata=True, deviceTested=False)
    write_record(out / "custom.json", summary)
    return summary


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work", type=Path, required=True)
    p.add_argument("--receipt", type=Path, required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--seconds", required=True, type=float)
    p.add_argument("--colors", required=True)
    p.add_argument("--editor", type=Path)
    args = p.parse_args()
    config = parameters(args.title, args.seconds, args.colors)
    work = args.work.resolve(strict=True)
    with sdk.operation_lock(work):
        return build_variant(work, args.receipt.resolve(strict=True), kit.recipe("fireworks"), config, args.editor)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(main(), indent=2))
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, zipfile.BadZipFile,
            subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "blocked", "error": str(exc)}))
        sys.exit(2)
