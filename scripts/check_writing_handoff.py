"""Check a local pair of repositories without running any companion code."""
import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(writing, engineering=ROOT):
    coordinator = engineering / "skills/mechanical-engineering-research/SKILL.md"
    text = coordinator.read_text(encoding="utf-8")
    prefix = r"https://github.com/hanhuark/scientific-writing-skills/blob/[^/]+/"
    paths = set(re.findall(prefix + r"([^)\s#]+)", text))
    commands = set(re.findall(r"/scientific-writing:([\w-]+)", text))
    if not paths or not commands:
        raise ValueError("No cross-package references or commands found")
    if re.search(r"technical-research-writing|\btrw-", text):
        raise ValueError("Obsolete writing namespace")
    required = paths | {f"commands/{name}.md" for name in commands}
    required.add("skills/scientific-writing/SKILL.md")
    missing = [path for path in sorted(required) if not (writing / path).is_file()]
    if missing:
        raise ValueError(f"Unresolved writing paths: {missing}")

    def headings(skill):
        file = skill / "assets/result-bindings-v1.csv"
        with file.open(encoding="utf-8-sig", newline="") as stream:
            return next(csv.reader(stream), [])

    first = headings(engineering / "skills/research-result-verification")
    second = headings(writing / "skills/claim-source-verification")
    if first != second or not {"claim_id", "result_id", "location", "unit"}.issubset(first):
        raise ValueError("Result binding v1 headers differ or are incomplete")
    print(f"Checked {len(paths)} references, {len(commands)} commands and result bindings v1")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("writing", type=Path)
    args = parser.parse_args()
    try:
        check(args.writing)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
