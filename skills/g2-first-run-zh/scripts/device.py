"""Register a known SiNGRAY G2 and deploy the pinned HMS Engine demonstration."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time


ENGINE_SHA256 = "6d9026dc5fae53ce8509101460592be055d7dd5a6965100bf3082eff9fd1f8f8"
PACKAGE = "com.singray.Engine"
COMPONENT = PACKAGE + "/top.xv.xrlib.launcher.XvARLauncher"


class DeviceError(Exception):
    pass


def adb_run(adb, args, timeout=20, check=True):
    result = subprocess.run(
        [adb, *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        encoding="utf-8", errors="replace", timeout=timeout, check=False,
    )
    output = result.stdout.strip()
    if check and result.returncode:
        raise DeviceError(output or "ADB command failed")
    return result.returncode, output


def find_transport(adb, serial):
    if not re.fullmatch(r"[A-Za-z0-9\[\]][A-Za-z0-9_.:\-\[\]]{0,239}", serial):
        raise DeviceError("Unsupported ADB serial format")
    _, output = adb_run(adb, ["devices", "-l"])
    for line in output.splitlines():
        fields = line.split()
        if len(fields) < 2 or fields[0] != serial:
            continue
        if fields[1] != "device":
            raise DeviceError("Target ADB state: " + fields[1])
        transport = re.search(r"\btransport_id:(\d+)\b", line)
        if not transport:
            raise DeviceError("ADB did not return a transport ID")
        return ["-t", transport.group(1)]
    raise DeviceError("Requested ADB target is not connected")


def identity(adb, target, identity_source=None):
    def read_prop(name):
        return adb_run(adb, [*target, "shell", "getprop", name])[1]

    sources = [identity_source] if identity_source else ["ro.serialno", "android_id"]
    for source in sources:
        if source == "ro.serialno":
            stable_id = read_prop("ro.serialno")
        elif source == "android_id":
            _, stable_id = adb_run(adb, [*target, "shell", "settings", "get", "secure", "android_id"])
            if not re.fullmatch(r"[a-fA-F0-9]{16}", stable_id):
                continue
        else:
            raise DeviceError("Invalid identity source in registration")
        if stable_id.lower() not in {"", "unknown", "null", "none", "0", "0000000000000000"}:
            break
    else:
        raise DeviceError("No usable serial number or Android ID on selected target")
    model = read_prop("ro.product.model")
    product = read_prop("ro.product.name")
    if not model or not product:
        raise DeviceError("Target returned an empty model or product")
    return {
        "model": model, "product": product, "identity_source": source,
        "identity_hash": hashlib.sha256(stable_id.encode("utf-8")).hexdigest(),
    }


def device_registration(registry, serial, seen=None):
    database = registry / "registrations.sqlite3"
    if seen is None and not database.is_file():
        raise DeviceError("Target has no G2 registration")
    if seen is not None:
        registry.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(database))
    try:
        with conn:
            if seen is not None:
                conn.execute("CREATE TABLE IF NOT EXISTS devices (serial TEXT PRIMARY KEY, identity TEXT NOT NULL)")
                conn.execute("INSERT OR IGNORE INTO devices VALUES (?, ?)", (serial, json.dumps(seen, sort_keys=True)))
            row = conn.execute("SELECT identity FROM devices WHERE serial = ?", (serial,)).fetchone()
            if row is None:
                raise DeviceError("Target has no G2 registration")
            saved = json.loads(row[0])
            if seen is not None and saved != seen:
                raise DeviceError("This serial is already registered to a different device identity")
            return saved
    finally:
        conn.close()


def engine_platform(adb, target):
    _, sdk = adb_run(adb, [*target, "shell", "getprop", "ro.build.version.sdk"])
    _, abi_list = adb_run(adb, [*target, "shell", "getprop", "ro.product.cpu.abilist"])
    abis = [abi.strip() for abi in abi_list.split(",")]
    if not sdk.isdecimal() or int(sdk) < 30 or "arm64-v8a" not in abis:
        raise DeviceError("Engine requires Android API 30+ and arm64-v8a")
    return {"android_api": int(sdk), "abis": abis}


def install_engine(adb, target, apk):
    if not apk.is_file():
        raise DeviceError("APK file not found")
    with tempfile.TemporaryDirectory(prefix="g2-engine-") as staging:
        staged = Path(staging) / "Engine.apk"
        digest = hashlib.sha256()
        with apk.open("rb") as source, staged.open("xb") as dest:
            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(chunk)
                dest.write(chunk)
        if digest.hexdigest() != ENGINE_SHA256:
            raise DeviceError("APK SHA-256 differs from the approved Engine.apk")
        _, existing = adb_run(adb, [*target, "shell", "pm", "path", PACKAGE], check=False)
        if any(line.startswith("package:") for line in existing.splitlines()):
            raise DeviceError("Engine already installed; launch it from the desktop or verify upgrade separately")
        # Android may replace an existing app by default. Explicitly request a fresh install.
        _, output = adb_run(adb, [*target, "install", "-R", str(staged)], timeout=300)
        if "Success" not in output.splitlines():
            raise DeviceError("ADB did not report a successful install: " + output)
    _, installed = adb_run(adb, [*target, "shell", "pm", "path", PACKAGE])
    if not any(line.startswith("package:") for line in installed.splitlines()):
        raise DeviceError("Installed package path could not be verified")
    _, launch = adb_run(adb, [*target, "shell", "am", "start", "-W", "-n", COMPONENT], timeout=90)
    if not re.search(r"^Status:\s*ok\s*$", launch, re.MULTILINE) or re.search(r"^\s*(?:Error|Exception)", launch, re.MULTILINE):
        raise DeviceError("Activity start was not confirmed: " + launch)
    for attempt in range(6):
        rc, pids = adb_run(adb, [*target, "shell", "pidof", PACKAGE], check=False)
        if rc == 0 and re.fullmatch(r"[1-9]\d*(?:\s+[1-9]\d*)*", pids):
            return {"package": PACKAGE, "activity": COMPONENT, "pids": pids.split(), "apk_sha256": ENGINE_SHA256}
        if attempt < 5:
            time.sleep(0.5)
    raise DeviceError("Activity start returned ok, but no package PID was observed")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    default_state = Path(os.environ.get("LOCALAPPDATA") or (Path.home() / ".local" / "state")) / "G2Pilot"
    parser.add_argument("--adb", default=shutil.which("adb") or "adb", help="Path to Android Platform-Tools adb")
    parser.add_argument("--registry", type=Path, default=default_state, help="Local registration directory")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("register", "check", "deploy"):
        sub = commands.add_parser(name)
        sub.add_argument("--serial", required=True, help="Exact serial from adb devices -l")
        if name == "register":
            sub.add_argument("--confirm-g2", required=True, action="store_true", help="Operator confirms this physical unit is a G2")
        if name == "deploy":
            sub.add_argument("--apk", required=True, type=Path, help="Pinned HMS Engine.apk")
    args = parser.parse_args(argv)
    try:
        transport = find_transport(args.adb, args.serial)
        if args.command == "register":
            seen = identity(args.adb, transport)
            device_registration(args.registry, args.serial, seen)
        else:
            saved = device_registration(args.registry, args.serial)
            seen = identity(args.adb, transport, saved["identity_source"])
            if seen != saved:
                raise DeviceError("Connected identity differs from G2 registration")
        result = {"ok": True, "command": args.command, "serial": args.serial, "model": seen["model"], "product": seen["product"]}
        if args.command in {"check", "deploy"}:
            result.update(engine_platform(args.adb, transport))
        if args.command == "deploy":
            result.update(install_engine(args.adb, transport, args.apk))
    except (DeviceError, OSError, sqlite3.Error, ValueError, subprocess.TimeoutExpired) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
