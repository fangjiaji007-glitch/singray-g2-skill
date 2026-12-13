"""Create a new local acceptance sheet from the skill's current test cards."""
import argparse
import csv
import json
import re
from pathlib import Path

UI = json.loads(Path(__file__).with_name("language.json").read_text("utf-8"))


def rows_from_cards(path):
    seen = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = [p.strip() for p in line.strip("|").split("|")]
        if not re.fullmatch(r"\d{2}\.\d+", parts[0]):
            continue
        if len(parts) != 3 or parts[0] in seen:
            raise ValueError("Check test card: " + line)
        seen.add(parts[0])
        yield ["SDK-" + parts[0], parts[1], parts[2], UI["pending"]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    rows = list(rows_from_cards(Path(__file__).resolve().parents[1] / "references/probes.md"))
    if not rows:
        parser.error("No test cards found")
    fields = UI["fields"]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    if args.out.exists():
        parser.error("Choose a new output file to preserve existing observations")
    with args.out.open("x", newline="", encoding="utf-8-sig") as target:
        writer = csv.writer(target)
        writer.writerow(fields)
        for row in rows:
            writer.writerow(row + [""] * (len(fields) - len(row)))
    print(len(rows), UI["pending"], args.out)
