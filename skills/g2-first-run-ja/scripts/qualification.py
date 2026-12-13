"""Fireworks build acceptance. The reference is an immutable comparison input, never a build input."""
import hashlib
import json
from pathlib import Path
import re
import struct
import zipfile

import unity_env as sdk


ROOT = Path(__file__).resolve().parent
REFERENCE = ROOT.parent / "assets/reference/G2StarterFireworks.apk"
GRADLE = Path("Library/Bee/Android/Prj/IL2CPP/Gradle")
IDENTITY = ("package", "launcher", "minSdk", "targetSdk", "compileSdkVersion",
            "versionCode", "versionName", "abi")
PINNED = ("Packages/manifest.json", "Packages/packages-lock.json", "ProjectSettings/ProjectVersion.txt")
NATIVE = ("libXvXRRenderPlugin.so", "libunity.so", "libil2cpp.so")


def read_json(path):
    return json.loads(path.read_text("utf-8-sig"))


def normalized_sha(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def runtime_fingerprint(blob, lib):
    """Hash the entire arm64 runtime except the build ID and .sym.so CRC.

    Read-only. Keep section headers, offsets, debug filename, executable code
    and all other bytes in the comparison. Reject unfamiliar ELF layouts.
    """
    if len(blob) < 64 or blob[:6] != b"\x7fELF\x02\x01" or blob[18:20] != b"\xb7\x00":
        raise ValueError("Expected AArch64 ELF64: " + lib)
    start = struct.unpack_from("<Q", blob, 40)[0]
    size, count, strings = struct.unpack_from("<HHH", blob, 58)
    if size != 64 or count > 2048 or strings >= count or start + count * size > len(blob):
        raise ValueError("Unexpected ELF section table: " + lib)
    sections = [struct.unpack_from("<IIQQQQIIQQ", blob, start + i*size) for i in range(count)]
    s = sections[strings]
    names = blob[s[4]:s[4]+s[5]]
    spans = []
    for name_index, kind, flags, _, pos, length, *_ in sections:
        name = names[name_index:].split(b"\0", 1)[0]
        if name not in (b".note.gnu.build-id", b".gnu_debuglink"):
            continue
        part = blob[pos:pos+length]
        if name == b".note.gnu.build-id":
            if (kind != 7 or flags != 2 or length not in (24, 36)
                    or part[:16] != struct.pack("<III",4,length-16,3) + b"GNU\0"):
                raise ValueError("Unexpected ELF build ID: " + lib)
            spans.append((pos+16, pos+length))
        else:
            expected = lib.replace(".so", ".sym.so").encode("ascii") + b"\0"
            if kind != 1 or flags or part[:-4] != expected.ljust((len(expected)+3)//4*4, b"\0"):
                raise ValueError("Unexpected ELF debug link: " + lib)
            spans.append((pos+length-4, pos+length))
    if len(spans) != 2:
        raise ValueError("Missing Unity runtime metadata: " + lib)
    out = hashlib.sha256()
    cursor = 0
    for left, right in sorted(spans):
        if not cursor <= left < right <= len(blob):
            raise ValueError("Invalid ELF ranges")
        out.update(memoryview(blob)[cursor:left])
        cursor = right
    out.update(memoryview(blob)[cursor:])
    return out.hexdigest()


def apk_facts(apk, all_entries=False):
    """Check native architecture and capture build identity independent of ZIP headers."""
    scanned = {}
    with zipfile.ZipFile(apk) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)):
            raise ValueError("Duplicate APK entries")
        boot = "assets/bin/Data/boot.config"
        if boot not in names:
            raise ValueError("Missing Unity boot configuration")
        guid = re.search(rb"^build-guid=([a-fA-F0-9]{32})\s*$", archive.read(boot), re.M)
        if not guid:
            raise ValueError("Missing Unity build GUID")
        files = sorted(n for n in names if n.endswith(".so") and n.startswith("lib/"))
        for lib in NATIVE:
            path = "lib/arm64-v8a/" + lib
            if path not in files:
                raise ValueError("Missing " + lib)
            with archive.open(path) as f:
                header = f.read(20)
            if header[:6] != b"\x7fELF\x02\x01" or header[18:20] != b"\xb7\x00":
                raise ValueError("Not an AArch64 ELF64 library: " + lib)
        stable = ["lib/arm64-v8a/" + NATIVE[0]]
        runtimes = {lib: runtime_fingerprint(archive.read("lib/arm64-v8a/" + lib), lib)
                    for lib in NATIVE[1:]}
        for name in names if all_entries else stable:
            h = hashlib.sha256()
            with archive.open(name) as f:
                for block in iter(lambda: f.read(1024 * 1024), b""):
                    h.update(block)
            scanned[name] = h.hexdigest()
    native = {"libraries": len(files), "inventorySha256": hashlib.sha256("\n".join(files).encode()).hexdigest(),
              "stable": {n: scanned[n] for n in stable}, "runtimeSha256": runtimes}
    return guid.group(1).decode("ascii"), native, scanned


def entry_comparison(original, candidate):
    both = original.keys() & candidate.keys()
    changed = sorted(n for n in both if original[n] != candidate[n])
    added = sorted(candidate.keys() - original.keys())
    removed = sorted(original.keys() - candidate.keys())
    return {"same": len(both) - len(changed), "changed": len(changed), "added": len(added),
            "removed": len(removed), "total": len(original.keys() | candidate.keys()),
            "changedNames": changed, "addedNames": added, "removedNames": removed}


def load_reference(app):
    data = read_json(ROOT / "reference.json")
    if (data.get("version") != app["version"] or data.get("sdk") != app["sdk"]
            or data.get("sourceHashes") != app["hashes"]
            or data.get("lockSha256") != normalized_sha(ROOT / "unity.lock.json")):
        raise ValueError("The sample sources, SDK lock and reference do not belong to one release")
    if data["referenceApkIncluded"]:
        if not REFERENCE.is_file() or REFERENCE.stat().st_size != data["bytes"] or sdk.sha256_file(REFERENCE) != data["sha256"]:
            raise ValueError("Reference APK is missing or changed. Restore the original kit; do not substitute another APK.")
    return data


def inspect_reference(app):
    data = load_reference(app)
    included = data["referenceApkIncluded"]
    return {"status": "reference_hash_verified" if included else "reference_metadata_only",
            "referenceApkIncluded": included, "referenceApk": str(REFERENCE) if included else None,
            "referenceSha256": data["sha256"], "referenceBytes": data["bytes"], "package": data["package"],
            "buildExecuted": False, "environmentVerified": False, "deviceTested": False}


def build_evidence(project, app, result, exit_code, guid):
    """Match this Unity run, its output path, its Gradle output and the embedded boot GUID."""
    apk, log = Path(result["apk"]).resolve(), Path(result["log"]).resolve()
    if (exit_code != 0 or log.parent != apk.parent or log.name != "Editor.log" or apk.name != app["apk"]
            or not log.is_file() or not apk.is_file()):
        return False
    if REFERENCE.is_file() and apk.samefile(REFERENCE):
        return False
    text = log.read_text("utf-8", errors="replace").replace("\\", "/")
    lines = text.splitlines()
    def has_arg(flag, value):
        return any(line == flag and lines[i + 1].strip('"') == value for i, line in enumerate(lines[:-1]))
    reports = re.findall(r"^G2Pilot result=([^\r\n]+)", text, re.M)
    if (not reports or not reports[-1].startswith("Succeeded errors=0 ")
            or not reports[-1].endswith(" output=" + apk.as_posix())
            or not has_arg("-projectPath", project.resolve().as_posix())
            or not has_arg("-buildTarget", "Android") or not has_arg("-executeMethod", app["entry"])
            or "[G2Fireworks] SCENE " + app["scene"] not in lines
            or "G2Pilot building {} with {} ({})".format(app["scene"],sdk.LOCK["editor"],sdk.LOCK["revision"]) not in lines
            or "Exiting batchmode successfully now!" not in text):
        return False
    gradle = project / GRADLE
    built = gradle / "launcher/build/outputs/apk/release/launcher-release.apk"
    boot = gradle / "unityLibrary/src/main/assets/bin/Data/boot.config"
    return (built.is_file() and boot.is_file() and "build-guid=" + guid in boot.read_text("utf-8").splitlines()
            and sdk.sha256_file(built) == result["sha256"] == sdk.sha256_file(apk))


def evaluate(base, app, project, result, exit_code):
    """Compare validated artifacts. Only qualify invokes this after building from a fresh copy."""
    apk = Path(result["apk"])
    full = base["referenceApkIncluded"]
    guid, native, entries = apk_facts(apk, full)
    comparison = None
    if full:
        if sdk.sha256_file(REFERENCE) != base["sha256"]:
            raise ValueError("Reference APK changed during the build")
        _, _, original = apk_facts(REFERENCE, True)
        comparison = entry_comparison(original, entries)
    checks = {
        "build": build_evidence(project, app, result, exit_code, guid),
        "inputs": (result.get("sdk") == base["sdk"] and result.get("entry") == app["entry"]
                   and all(sdk.sha256_file(project / p) == h for p, h in base["sourceHashes"].items())
                   and all(normalized_sha(project / p) == h for p, h in base["projectHashes"].items())),
        "signature": bool(result.get("apkVerified") and result.get("signatureSchemes")
                          and re.fullmatch("[0-9a-fA-F]{64}", result.get("signerSha256", ""))),
        "identity": all(result.get(k) == base[k] for k in IDENTITY),
        "scene": (result.get("scene") == app["scene"] and result.get("fireworksContentVerified") is True
                  and result.get("defaultGreetingPresent") is True),
        "permissions": sorted(result["permissionNames"]) == base["permissionNames"],
        "native": native == base["native"],
    }
    def short(info):
        return {key: info[key] for key in ("sha256", "bytes", "signerSha256")}
    return {"status": "environment_verified" if all(checks.values()) else "review_required",
            "kit": app["version"], "sdk": app["sdk"], "editor": sdk.LOCK["editor"],
            "package": result["package"], "reference": short(base), "rebuilt": short(result),
            "referenceApkIncluded": full, "checks": checks, "entries": comparison,
            "byteIdentical": base["sha256"] == result["sha256"],
            "signerIdentical": base["signerSha256"] == result["signerSha256"],
            "referenceGuid": base["buildGuid"], "rebuiltGuid": guid,
            "permissionNameCount": result["permissionNameCount"],
            "buildWarnings": result["buildWarnings"], "deviceTested": False,
            "missingScriptObjects": result.get("missingScriptObjects", []),
            "nativeEvidence": native,
            "nativeDifferences": [k for k in native if native[k] != base["native"].get(k)],
            "identityDifferences": [k for k in IDENTITY if result.get(k) != base[k]],
            "addedPermissions": sorted(set(result["permissionNames"]) - set(base["permissionNames"])),
            "removedPermissions": sorted(set(base["permissionNames"]) - set(result["permissionNames"]))}
