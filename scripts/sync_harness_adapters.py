#!/usr/bin/env python3
"""Generate thin Agent Skills adapters without duplicating canonical guidance."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CANONICAL_SKILLS = ROOT / "skills"
HARNESS_ROOTS = {
    "Google Antigravity": ROOT / ".agents" / "skills",
    "Cursor": ROOT / ".cursor" / "skills",
}


def parse_skill(path: Path) -> tuple[str, str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(
        r"---\s*\nname:\s*(?P<name>[^\n]+)\n"
        r"description:\s*(?P<description>[^\n]+)\n---\s*\n"
        r"#\s+(?P<title>[^\n]+)",
        text,
    )
    if not match:
        raise ValueError(f"invalid skill frontmatter or heading: {path}")
    return (
        match.group("name").strip(),
        match.group("description").strip(),
        match.group("title").strip(),
    )


def adapter_text(harness: str, name: str, description: str, title: str) -> str:
    return f"""---
name: {name}
description: {description}
---

# {title}

This is the {harness} entrypoint for this repository.

Read and follow the [canonical skill](../../../skills/{name}/SKILL.md). The canonical skill owns the domain guidance, references, templates, scripts, and output contract. Interpret its relative links from the canonical skill directory.

Use this entrypoint when working in {harness} with this repository as the workspace. Do not create a separate {harness}-specific copy of the research guidance; update the canonical bundle instead.
"""


def write_adapters() -> list[Path]:
    written: list[Path] = []
    for source in sorted(CANONICAL_SKILLS.glob("*/SKILL.md")):
        name, description, title = parse_skill(source)
        for harness, harness_root in HARNESS_ROOTS.items():
            target = harness_root / name / "SKILL.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(adapter_text(harness, name, description, title), encoding="utf-8")
            written.append(target)
    return written


if __name__ == "__main__":
    for adapter in write_adapters():
        print(adapter.relative_to(ROOT).as_posix())
