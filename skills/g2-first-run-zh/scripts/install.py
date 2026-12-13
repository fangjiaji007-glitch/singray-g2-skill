"""Install only this language/edition from an unpacked release. Python 3.8+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time

SOURCE = Path(__file__).resolve().parents[1]
UI = json.loads((SOURCE / "scripts/language.json").read_text(encoding="utf-8"))
PATHS = {"codex": ".agents", "claude-code": ".claude", "cursor": ".cursor", "copilot": ".github"}


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for part in iter(lambda: stream.read(1024*1024), b""):
            h.update(part)
    return h.hexdigest()


def publish(stage, target):
    """A newly copied APK can be held open briefly by another Windows process."""
    deadline = time.monotonic() + 15
    while True:
        if target.exists() or target.is_symlink():
            raise ValueError(UI["conflict"] + " " + str(target))
        try:
            stage.rename(target)
            return
        except OSError as exc:
            if getattr(exc, "winerror", None) not in (5, 32, 33) or time.monotonic() >= deadline:
                raise
            time.sleep(0.5)


def install(agent, project):
    root = (project or Path.home()).resolve(strict=True)
    if not root.is_dir() or root == SOURCE or SOURCE in root.parents:
        raise ValueError(UI["invalid"])
    name = "g2-first-run-" + UI["code"]
    if name not in ("g2-first-run-zh","g2-first-run-ja","g2-first-run-en"):
        raise ValueError(UI["invalid"])
    parent = root / PATHS[agent] / "skills"
    target = parent / name
    if target.resolve() != target:
        raise ValueError(UI["conflict"])
    inventory = json.loads((SOURCE / "files.json").read_text(encoding="utf-8"))
    for key, expected in inventory.items():
        path = (SOURCE / key).resolve(strict=True)
        if SOURCE not in path.parents or path != SOURCE / key or not path.is_file() or digest(path) != expected:
            raise ValueError(UI["failed"] + " " + key)
    if "SKILL.md" not in inventory or "scripts/first_run.py" not in inventory:
        raise ValueError(UI["failed"])
    keys = list(inventory) + ["files.json"]
    if target.exists():
        if target == SOURCE or all((target/key).is_file() and
                digest(target/key) == digest(SOURCE/key) for key in keys):
            print(UI["unchanged"], target)
            return
        raise ValueError(UI["conflict"] + " " + str(target))
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=parent, prefix=".install-") as tmp:
        stage = Path(tmp) / name
        for key in keys:
            out = stage / key
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / key, out)
            if key in inventory and digest(out) != inventory[key]:
                raise ValueError(UI["failed"] + " " + key)
        publish(stage, target)
    print(UI["installed"], target)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--agent", required=True, choices=PATHS)
    p.add_argument("--project", type=Path, help="Existing project root. Default: current user's home.")
    options = p.parse_args()
    try:
        install(options.agent, options.project)
        print(UI["next"], ("$" if options.agent == "codex" else "/") + "g2-first-run-" + UI["code"])
    except (OSError, ValueError) as exc:
        print(UI["failed"], str(exc), file=sys.stderr)
        sys.exit(2)
