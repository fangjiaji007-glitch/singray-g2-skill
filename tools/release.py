"""Synchronize editions and build Lite or Full release assets."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("zh", "ja", "en")
NAME = "g2-first-run-"
BASE = ROOT / "skills" / (NAME + "zh")
VERSION = json.loads((BASE / "scripts/release.json").read_text("utf-8"))["version"]
APK = "assets/reference/G2StarterFireworks.apk"
REF = "scripts/reference.json"
DOCS = ["SKILL.md"] + ["references/"+p+".md" for p in ("device", "build", "measure", "examples", "probes")]
SHARED = ["scripts/"+p for p in ("android_archives.py", "cached_installer.ps1", "checklist.py", "customize.py",
    "device.py", "first_run.py", "install.py", "qualification.py", "reference.json", "release.json", "unity.lock.json",
    "unity_env.py", "unity_setup.py", "unity/Editor/PilotBuild.cs")] + [
    "assets/" + p + ".cs" for p in ("G2Fireworks", "G2FireworksBuilder", "G2ImuProbe", "G2RgbProbe")]
LAUNCHERS = {"Install-Codex.cmd": "codex", "Install-Claude-Code.cmd": "claude-code"}
ITEMS = DOCS + SHARED + list(LAUNCHERS) + ["scripts/language.json"]
PYTHON_HINT = {"zh":"请先安装 Python 3.8 或更高版本。", "ja":"Python 3.8 以降をインストールしてください。",
               "en":"Please install Python 3.8 or later."}


def encode(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()


def launcher(lang, agent):
    command = fr'''@echo off
setlocal
chcp 65001 >nul
set PYTHONUTF8=1
py -3 -B -c "import sys;sys.exit(sys.version_info[:2] < (3,8))" >nul 2>nul
if not errorlevel 1 goto usepy
python -B -c "import sys;sys.exit(sys.version_info[:2] < (3,8))" >nul 2>nul
if errorlevel 1 goto missing
python -B "%~dp0scripts\install.py" --agent {agent}
goto finish
:usepy
py -3 -B "%~dp0scripts\install.py" --agent {agent}
:finish
set "rc=%errorlevel%"
pause
exit /b %rc%
:missing
echo {PYTHON_HINT[lang]}
pause
exit /b 2
'''
    return command.replace("\n", "\r\n").encode("utf-8")


def distribution(lang, sync):
    root = ROOT / "skills" / (NAME + lang)
    contents = {}
    for item in ITEMS:
        target = root / item
        if item in SHARED:
            source = (ROOT / "tools/customize.py") if item == "scripts/customize.py" else BASE / item
            data = source.read_bytes().replace(b"\r\n", b"\n")
        elif item in LAUNCHERS:
            data = launcher(lang, LAUNCHERS[item])
        else:
            data = target.read_bytes().replace(b"\r\n", b"\n")
        if sync and (not target.exists() or target.read_bytes() != data):
            target.parent.mkdir(exist_ok=True, parents=True)
            target.write_bytes(data)
        if target.read_bytes() != data:
            raise ValueError("Run --sync to align editions: " + item)
        contents[item] = data
    meta = contents["SKILL.md"].decode()
    if not meta.startswith("---\nname: "+NAME+lang+"\n") or ('version: "'+VERSION+'"') not in meta:
        raise ValueError("Invalid skill metadata " + lang)
    cards = re.findall(r"^\|\s*(\d{2}\.\d+)\s*\|",contents["references/probes.md"].decode(),re.M)
    zh = re.findall(r"^\|\s*(\d{2}\.\d+)\s*\|",(BASE/"references/probes.md").read_text("utf-8"),re.M)
    if len(cards) != 82 or cards != zh:
        raise ValueError("Missing or out-of-order test cards " + lang)
    all_text = "\n".join(v.decode("utf-8") for v in contents.values())
    if re.search(r"(?i)(WXWork|[A-Z]:[/\\](workspace|Users|G2-Customer)|BEGIN .*PRIVATE KEY|@gmail\.com|gh[pousr]_\w{24,})", all_text):
        raise ValueError("Unexpected local or private material " + lang)
    if lang == "en" and re.search(r"[\u3040-\u30ff\u4e00-\u9fff]",all_text):
        raise ValueError("Non-English text in English kit")
    pin = json.loads(contents[REF])
    if pin["referenceApkIncluded"] or pin["version"] != VERSION or pin["lockSha256"] != sha(contents["scripts/unity.lock.json"]):
        raise ValueError("Invalid source release")
    if sorted(pin["sourceHashes"].values()) != sorted(sha(contents[p]) for p in
            ("assets/G2Fireworks.cs","assets/G2FireworksBuilder.cs","scripts/unity/Editor/PilotBuild.cs")):
        raise ValueError("Rebuild the reference APK before changing the sample")
    contents["files.json"] = encode({k:sha(v) for k,v in contents.items()})
    if sync:
        (root/"files.json").write_bytes(contents["files.json"])
    if (root/"files.json").read_bytes() != contents["files.json"]:
        raise ValueError("Outdated files.json")
    return contents


def entry(name, binary=False):
    x = zipfile.ZipInfo(name, (2026,12,14,0,0,0))
    x.compress_type = zipfile.ZIP_STORED if binary else zipfile.ZIP_DEFLATED
    x.external_attr = 0o100644 << 16
    return x


def lite(lang, files, output):
    if set(files) != set(ITEMS) | {"files.json"} or json.loads(files[REF])["referenceApkIncluded"]:
        raise ValueError("Expected the source-only skill file list")
    prefix = NAME + lang + "/"
    output.mkdir(parents=True, exist_ok=True)
    target = output / ("G2-First-Run-" + VERSION + "-" + lang + "-Lite.zip")
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        zpath = Path(tmp) / target.name
        with zipfile.ZipFile(zpath, "w") as archive:
            for name, data in sorted(files.items()):
                archive.writestr(entry(prefix + name), data)
        with zipfile.ZipFile(zpath) as archive:
            if len(archive.namelist()) != len(files) or any(
                    archive.read(prefix + name) != data for name, data in files.items()):
                raise ValueError("ZIP content mismatch")
        if target.exists() and file_sha(target) != file_sha(zpath):
            raise FileExistsError("Use a new output directory for a revised release")
        if not target.exists():
            os.replace(zpath, target)
    return target


def full(lang, files, apk, output):
    data = files.copy()
    pin = json.loads(data[REF])
    if apk.stat().st_size != pin["bytes"] or file_sha(apk) != pin["sha256"]:
        raise ValueError("Wrong reference binary")
    data[REF] = encode(dict(pin,referenceApkIncluded=True))
    manifest = {k:sha(v) for k,v in data.items() if k!="files.json"}
    manifest[APK] = pin["sha256"]
    data["files.json"] = encode(manifest)
    prefix = NAME + lang + "/"
    output.mkdir(parents=True,exist_ok=True)
    target = output / ("G2-First-Run-" + VERSION + "-" + lang + "-Full.zip")
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        zpath = Path(tmp)/target.name
        with zipfile.ZipFile(zpath,"w") as z:
            for n,b in sorted(data.items()):
                z.writestr(entry(prefix+n),b)
            with z.open(entry(prefix+APK,True),"w") as out, apk.open("rb") as src:
                shutil.copyfileobj(src,out,1024*1024)
        with zipfile.ZipFile(zpath) as z:
            if len(z.namelist())!=len(data)+1 or any(z.read(prefix+n)!=b for n,b in data.items()):
                raise ValueError("ZIP content mismatch")
            h=hashlib.sha256()
            with z.open(prefix+APK) as source:
                for block in iter(lambda:source.read(1024*1024),b""):
                    h.update(block)
            if h.hexdigest()!=pin["sha256"]:
                raise ValueError("Damaged APK in archive")
        if target.exists() and file_sha(target)!=file_sha(zpath):
            raise FileExistsError("Use a new output directory for a revised release")
        if not target.exists():
            os.replace(zpath,target)
    return target


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--sync",action="store_true",help="Copy common code from the zh edition, update manifests")
    cli.add_argument("--lang",choices=LANGS)
    mode=cli.add_mutually_exclusive_group()
    mode.add_argument("--lite",action="store_true",help="Package the public source-only editions")
    mode.add_argument("--apk",type=Path)
    cli.add_argument("--out",type=Path)
    args=cli.parse_args()
    if bool(args.lite or args.apk)!=bool(args.out):
        cli.error("For a release, use --out with either --lite or --apk")
    lines=[]
    for lang in ([args.lang] if args.lang else LANGS):
        contents=distribution(lang,args.sync)
        print(lang,len(contents),"files validated")
        if args.out:
            item=lite(lang,contents,args.out) if args.lite else full(lang,contents,args.apk,args.out)
            lines.append(file_sha(item)+"  "+item.name)
            print(lines[-1])
    if lines and not args.lang:
        (args.out/"SHA256SUMS.txt").write_bytes(("\n".join(lines)+"\n").encode("ascii"))
