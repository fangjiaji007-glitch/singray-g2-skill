"""Check or restore the nine Windows Android ZIPs of Unity 2022.3.62f3.

Use only after the local user has approved the applicable terms. This utility
does not start a download, accept an agreement, change a license or run a tool.
--android is the AndroidPlayer folder of the intended Editor, or a new staging
directory. The default is a read-only archive check. --install adds missing
files and refuses to overwrite existing ones, including partially installed SDKs.
"""
import argparse
from contextlib import ExitStack
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import sys
import tempfile
import zipfile


# Windows x64, 96770f904ca7. Filenames and installed paths follow Unity's
# release metadata (destination and extractedPathRename). SHA-256 calculated
# from the official files, including modules without a Unity integrity field.
# Each tuple is (filename, digest, ZIP root to strip, AndroidPlayer subfolder).
ARCHIVES = (
    ("android-ndk-r23b-windows.zip",
     "36270f8b2cfdd940f410bd8ffe6ce86ffaa8e87ff1c4fd4a8be5130268357778",
     "android-ndk-r23b", "NDK"),
    ("build-tools_r34-windows.zip",
     "9be665ad74ef22bf0e489b37db465074484df79b95f26d759945d5c25a47b326",
     "android-14", "SDK/build-tools/34.0.0"),
    ("commandlinetools-win-8092744_latest.zip",
     "5de99ed67cb2e30fe443baf8b282d1b0b6247d0c25c6d888a7e8657b3b35c281",
     "cmdline-tools", "SDK/cmdline-tools/6.0"),
    ("jdk11.0.14.1-1_85218201fea144521d643808d167605d6d46cd4fe44ee4001991a3a4b76fdd64.zip",
     "85218201fea144521d643808d167605d6d46cd4fe44ee4001991a3a4b76fdd64",
     "", "OpenJDK"),
    ("platform-34-ext7_r02.zip",
     "5323311cc3e4ad614f0b8053c72b651726f3422448cedd39e48f00737cda8ad0",
     "android-34", "SDK/platforms/android-34"),
    ("platform-35_r01.zip",
     "ec20a0a65704e1b2554f8e3eebf588ef260569673c848c01aff2e29c28734cf4",
     "android-35", "SDK/platforms/android-35"),
    ("platform-36_r02.zip",
     "37607369a28c5b640b3a7998868d45898ebcb777565a0e85f9acf36f29631d2e",
     "android-36", "SDK/platforms/android-36"),
    ("platform-tools_r32.0.0-windows.zip",
     "41f4c7512b32cbb3f8c624c20b56326abb692a6f169b03b4b63b6c5a6fdbb08c",
     "platform-tools", "SDK/platform-tools"),
    ("sdk-tools-windows-4333796.zip",
     "7e81d69c303e47a4f0e748a6352d85cd0c8fd90a5a95ae4e076b5e5f960d3c7a",
     "tools", "SDK/tools"),
)
BLOCK = 1024 * 1024


def local_path(path):
    absolute = os.path.abspath(str(path))
    if os.name == "nt":
        if absolute.startswith(("\\\\?\\", "\\\\.\\")):
            raise ValueError("Supply a normal drive or UNC pathname.")
        if absolute.startswith("\\\\"):
            absolute = "\\\\?\\UNC\\" + absolute[2:]
        else:
            absolute = "\\\\?\\" + absolute
    return Path(absolute)


def check_path(path):
    """Never traverse a pre-existing symlink, mount point or junction."""
    try:
        data = path.lstat()
    except FileNotFoundError:
        return False
    if stat.S_ISLNK(data.st_mode) or getattr(data, "st_file_attributes", 0) & 0x400:
        raise ValueError("Refusing redirected installation path: " + str(path))
    return True


def check_ancestors(path, checked):
    if path in checked:
        return
    if path.parent != path:
        check_ancestors(path.parent, checked)
    if check_path(path) and not path.is_dir():
        raise ValueError("Expected directory: " + str(path))
    checked.add(path)


def open_archive(cache, name, digest, stack):
    # Some launches leave a '(1)' duplicate behind. Trust only pinned bytes.
    source = Path(name)
    variants = [cache / name] + sorted(cache.glob(source.stem + " ([0-9]*)" + source.suffix))
    for path in variants:
        if not path.is_file():
            continue
        stream = stack.enter_context(path.open("rb"))
        h = hashlib.sha256()
        for block in iter(lambda: stream.read(BLOCK), b""):
            h.update(block)
        if h.hexdigest() == digest:
            stream.seek(0)
            return stack.enter_context(zipfile.ZipFile(stream))
        stream.close()
    raise ValueError("Missing or unrecognized ZIP in the selected cache: " + name)


def member_path(info, strip):
    if info.orig_filename != info.filename:
        raise ValueError("Unexpected ZIP filename normalization.")
    parts = info.filename.split("/")
    if strip and parts.pop(0) != strip:
        raise ValueError("Unexpected top-level folder: " + info.filename)
    if not parts or info.external_attr >> 28 == 10:
        raise ValueError("Unexpected ZIP member: " + info.filename)
    for part in parts:
        reserved = os.path.isreserved(part) if hasattr(os.path, "isreserved") else Path(part).is_reserved()
        if (not part or part in (".", "..") or part.endswith((" ", ".")) or
                ":" in part or "\\" in part or reserved):
            raise ValueError("Unsafe member path: " + info.filename)
    return Path(*parts)


def matches(archive, member, path):
    if not path.is_file() or path.stat().st_size != member.file_size:
        return False
    with archive.open(member) as src, path.open("rb") as dst:
        while True:
            block = src.read(BLOCK)
            if block != dst.read(BLOCK):
                return False
            if not block:
                return True


def restore(cache, android, install):
    if install and os.name != "nt":
        raise ValueError("Installation is supported on Windows only.")
    if android == android.parent or android == cache or cache in android.parents or android in cache.parents:
        raise ValueError("Select separate cache and AndroidPlayer folders, not a volume root.")
    checked = set()
    check_ancestors(android, checked)
    tasks, seen = [], set()
    with ExitStack() as stack:
        for name, digest, strip, destination in ARCHIVES:
            archive = open_archive(cache, name, digest, stack)
            folder = android / destination
            check_ancestors(folder, checked)
            present = folder.exists()
            for member in archive.infolist():
                if member.is_dir():
                    continue
                target = folder / member_path(member, strip)
                if target in seen:
                    raise ValueError("Duplicate path: " + str(target))
                seen.add(target)
                if present:
                    check_ancestors(target.parent, checked)
                    if check_path(target):
                        if not matches(archive, member, target):
                            raise ValueError("Preserving a different installed file: " + str(target))
                        continue
                tasks.append((archive, member, target))
        needed = sum(member.file_size for _, member, _ in tasks)
        result = {"verifiedZips": len(ARCHIVES), "archiveFiles": len(seen),
                  "matchingFiles": len(seen) - len(tasks), "missingFiles": len(tasks),
                  "bytesToAdd": needed, "installedFiles": 0}
        if not install or not tasks:
            return result
        android.mkdir(parents=True, exist_ok=True)
        if shutil.disk_usage(android).free < needed:
            raise ValueError("Insufficient free space for the missing Android files.")
        # Publish a file only after the whole entry has passed ZipFile's CRC
        # check. Windows rename refuses to replace a concurrently created path.
        with tempfile.TemporaryDirectory(prefix=".g2-unpack-", dir=str(android)) as temp:
            stage = Path(temp) / "pending"
            made = set()
            for archive, member, target in tasks:
                if target.parent not in made:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    made.add(target.parent)
                with archive.open(member) as src, stage.open("xb") as dst:
                    shutil.copyfileobj(src, dst, BLOCK)
                stage.rename(target)
        result.update(installedFiles=len(tasks), missingFiles=0, bytesToAdd=0)
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", required=True, type=Path, help="Folder containing the original Unity Hub ZIPs")
    parser.add_argument("--android", required=True, type=Path, help="AndroidPlayer folder or clean staging root")
    parser.add_argument("--install", action="store_true", help="Add missing files after user approval of terms")
    args = parser.parse_args()
    result = restore(local_path(args.cache), local_path(args.android), args.install)
    result["status"] = "installed" if args.install else "checked"
    return result


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(main(), ensure_ascii=False, indent=2))
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as error:
        print(json.dumps({"status": "blocked", "error": str(error)}, ensure_ascii=False))
        sys.exit(2)

