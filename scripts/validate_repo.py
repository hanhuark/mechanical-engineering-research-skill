#!/usr/bin/env python3
"""Validate repository packaging, docs links, commands, and eval fixtures."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.4.0"


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


def require_file(path: str) -> Path:
    full = ROOT / path
    if not full.is_file():
        fail(f"missing required file: {path}")
    return full


def require_dir(path: str) -> Path:
    full = ROOT / path
    if not full.is_dir():
        fail(f"missing required directory: {path}")
    return full


def load_json(path: str):
    try:
        return json.loads(require_file(path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {path}: {exc}")


def validate_manifests() -> None:
    codex = load_json(".codex-plugin/plugin.json")
    claude = load_json(".claude-plugin/plugin.json")

    for name, data in [("Codex", codex), ("Claude", claude)]:
        if data.get("name") != "thermal-fluid-research-workflow":
            fail(f"{name} manifest has unexpected plugin name")
        if data.get("version") != VERSION:
            fail(f"{name} manifest version must be {VERSION}")
        if not data.get("description"):
            fail(f"{name} manifest is missing description")

    if codex.get("skills") != "./skills/":
        fail("Codex manifest must point skills to ./skills/")

    for keyword in ["cfd", "heat-transfer", "fluid-dynamics", "mechanical-engineering"]:
        if keyword not in codex.get("keywords", []):
            fail(f"Codex manifest missing keyword: {keyword}")


def validate_commands() -> None:
    command_dir = require_dir("commands")
    commands = sorted(command_dir.glob("*.md"))
    if len(commands) < 14:
        fail("expected at least 14 command prompts")

    for command in commands:
        text = command.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            fail(f"{command.relative_to(ROOT)} missing frontmatter")
        if "description:" not in text.split("---", 2)[1]:
            fail(f"{command.relative_to(ROOT)} missing description in frontmatter")
        if "Expected output:" not in text:
            fail(f"{command.relative_to(ROOT)} missing Expected output section")


def validate_eval_fixtures() -> None:
    data = load_json("tests/thermal-fluid-evals/prompt-fixtures.json")
    if not isinstance(data, list):
        fail("eval fixture file must contain a list")
    if len(data) < 10:
        fail("expected at least 10 thermal-fluid eval fixtures")

    seen = set()
    for item in data:
        item_id = item.get("id")
        if not item_id or item_id in seen:
            fail("eval fixtures must have unique non-empty ids")
        seen.add(item_id)
        if not item.get("prompt"):
            fail(f"eval fixture {item_id} missing prompt")
        checks = item.get("expected_checks")
        if not isinstance(checks, list) or len(checks) < 3:
            fail(f"eval fixture {item_id} must include at least three expected checks")


def validate_markdown_links() -> None:
    markdown_files = [
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and path.name.upper() != "LICENSE"
    ]
    link_pattern = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")

    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        for raw_link in link_pattern.findall(text):
            link = raw_link.strip()
            if not link or link.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target = link.split("#", 1)[0]
            if not target:
                continue
            target_path = (path.parent / target).resolve()
            try:
                target_path.relative_to(ROOT)
            except ValueError:
                fail(f"{path.relative_to(ROOT)} links outside repo: {raw_link}")
            if not target_path.exists():
                fail(f"{path.relative_to(ROOT)} has broken link: {raw_link}")


def validate_docs() -> None:
    for required in [
        "README.md",
        "README.zh-CN.md",
        "README.zh-TW.md",
        "QUICKSTART.md",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "assets/workflow.mmd",
        "examples/showcase/README.md",
        "docs/GITHUB_TOPICS.md",
        "docs/ANTIGRAVITY.md",
        "docs/HARNESS_COMPATIBILITY.md",
        ".agents/skills/mechanical-engineering-research/SKILL.md",
    ]:
        require_file(required)

    workflow = require_file("assets/workflow.mmd").read_text(encoding="utf-8")
    if "flowchart TB" not in workflow or "Rigor Gate" not in workflow:
        fail("workflow.mmd does not contain expected workflow diagram")


def validate_skill_resources() -> None:
    skill = require_file("skills/mechanical-engineering-research/SKILL.md")
    text = skill.read_text(encoding="utf-8")
    frontmatter = text.split("---", 2)[1]
    keys = [line.split(":", 1)[0].strip() for line in frontmatter.splitlines() if ":" in line]
    if keys != ["name", "description"]:
        fail("skill frontmatter must contain only name and description")

    for required in [
        "skills/mechanical-engineering-research/scripts/audit_latex_project.py",
        "skills/mechanical-engineering-research/scripts/audit_data_manifest.py",
        "skills/mechanical-engineering-research/scripts/audit_style_calibration.py",
        "skills/mechanical-engineering-research/scripts/audit_technical_writing.py",
        "skills/mechanical-engineering-research/assets/templates/claim-evidence-ledger.csv",
        "skills/mechanical-engineering-research/assets/templates/symbol-unit-convention-ledger.csv",
        "skills/mechanical-engineering-research/assets/templates/data-rights-manifest.csv",
        "skills/mechanical-engineering-research/assets/templates/reviewer-response-matrix.csv",
        "skills/mechanical-engineering-research/assets/templates/response-to-reviewers.md",
        "skills/mechanical-engineering-research/assets/templates/reproducibility-manifest.json",
        "skills/mechanical-engineering-research/assets/templates/benchmark-dataset-readme.md",
        "skills/mechanical-engineering-research/assets/templates/author-decision-record.md",
    ]:
        require_file(required)
    load_json("skills/mechanical-engineering-research/assets/templates/reproducibility-manifest.json")

    style_files = {
        "skills/mechanical-engineering-research/SKILL.md": [
            "For a manuscript authored or supervised by Han Hu",
            "research-logo-and-identity.md",
        ],
        "skills/mechanical-engineering-research/references/research-logo-and-identity.md": [
            "Complete The Brief Before Generating",
            "Use the selected candidate as the visual source",
            "SHA-256",
        ],
        "skills/mechanical-engineering-research/references/paper-writing-style.md": [
            "Paragraph And Sentence Construction",
            "Do not use the word \"panel\" in manuscript text or captions",
            "Avoid one-sentence paragraphs",
        ],
        "skills/mechanical-engineering-research/references/anti-formulaic-writing.md": [
            "Use quantitative results selectively",
            "Term Legitimacy",
            "Vague And Repeated Terms",
            "Reader Focus And Modifier Load",
            "Avoid unspaced em dashes in technical prose",
            "which leaves",
            "not a zero count",
        ],
        "skills/mechanical-engineering-research/references/scientific-figure-and-artifact-qa.md": [
            "Write captions as complete, descriptive prose",
            "Default Word Format",
            "Times New Roman, 11 pt",
            "max, k=2 uncertainty",
        ],
        "skills/mechanical-engineering-research/references/han-hu-research-style.md": [
            "Patterns From Author Revisions Of AI Drafts",
            "End the abstract on the strongest physical finding",
            "Write the conclusion as one connected paragraph",
            "measured on prose only",
            "Use Arial for all figure text",
            "Refer to subfigures as `Fig. 6a`",
            "Do not treat combining datasets, building a map, or running a model as the innovation by itself",
        ],
        "skills/mechanical-engineering-research/references/han-hu-style-calibration-protocol.md": [
            "Retrieve two to four corpus entries",
            "Do not present a Codex-generated revision as a Han Hu author edit",
        ],
        "skills/mechanical-engineering-research/references/manuscript-revision-submission.md": [
            "Do not substitute a passive limitation statement",
            "Recommend the substantive response",
            "private revision roadmap",
        ],
        "skills/mechanical-engineering-research/references/research-workflow-and-revision.md": [
            "Seven Stages",
            "Build The Evidence Map",
            "revision roadmap",
            "Minimal Handoff Record",
        ],
        "skills/mechanical-engineering-research/references/author-guided-ai-writing.md": [
            "## 1. Interview the author",
            "Story-level questions carry no suggested answer",
            "Facts are the AI's job; decisions are the author's",
            "at most two follow-ups",
            "[OPEN",
            "author-decision-record.md",
            "one unit as the task",
            "Load the author's style references before proposing any wording",
            "earlier version the author approved",
            "Analysis requests between rounds",
            "Run the prose metrics on every unit draft",
        ],
        "skills/research-writing-literature/SKILL.md": [
            "interview me",
            "author-interview-question-bank.md",
        ],
        "commands/me-author-guided-writing.md": [
            "Do not construct the author's answers",
            "author-decision-record.md",
            "consistency pass",
        ],
        "skills/mechanical-engineering-research/references/author-interview-question-bank.md": [
            "A complete answer is specific, comparative, bounded, and traceable",
            "Round 1: Story",
            "does not establish",
        ],
    }
    for path, required_phrases in style_files.items():
        content = require_file(path).read_text(encoding="utf-8")
        for phrase in required_phrases:
            if phrase not in content:
                fail(f"{path} is missing manuscript-style safeguard: {phrase}")

    focused_skills = {
        "thermal-fluid-analysis": "Analyze thermal-fluid engineering systems",
        "research-writing-literature": "Write and revise rigorous research narratives",
        "research-proposal-development": "Develop research proposals",
        "research-data-analysis": "Design and analyze engineering experiments or simulations",
        "research-slide-design": "Design clean, graphics-first technical presentations",
        "research-mentor-review": "Provide constructive, evidence-based research mentoring feedback",
        "reviewer-author-loop": "Iterative manuscript improvement workflow",
        "research-schematic-design": "Create publication-quality, editable scientific and engineering schematics",
    }
    for skill_name, expected_description in focused_skills.items():
        skill_path = f"skills/{skill_name}/SKILL.md"
        focused_text = require_file(skill_path).read_text(encoding="utf-8")
        if f"name: {skill_name}" not in focused_text.split("---", 2)[1]:
            fail(f"{skill_path} has unexpected skill name")
        if expected_description not in focused_text:
            fail(f"{skill_path} is missing its focused purpose")

    require_file("skills/research-writing-literature/references/anti-formulaic-writing.md")
    require_file("skills/mechanical-engineering-research/references/research-workflow-and-revision.md")
    require_file("skills/mechanical-engineering-research/references/budget-and-justification.md")
    require_file("skills/research-proposal-development/references/budget-and-justification.md")
    for required in [
        "skills/research-schematic-design/references/schematic-brief.md",
        "skills/research-schematic-design/references/schematic-workflow.md",
        "skills/research-schematic-design/references/scientific-visual-qa.md",
        "skills/research-schematic-design/assets/templates/schematic-brief.yaml",
    ]:
        require_file(required)


def validate_reference_copies() -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    from sync_reference_copies import stale_copies

    stale = stale_copies()
    if stale:
        names = ", ".join(path.relative_to(ROOT).as_posix() for path in stale)
        fail(f"sub-skill reference copies differ from the coordinator references: {names}. "
             "Run python scripts/sync_reference_copies.py")


def validate_harness_adapters() -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    from sync_harness_adapters import adapter_text, parse_skill

    for source in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name, description, title = parse_skill(source)
        for harness, directory in [
            ("Google Antigravity", ".agents/skills"),
            ("Cursor", ".cursor/skills"),
        ]:
            adapter_path = require_file(f"{directory}/{name}/SKILL.md")
            expected = adapter_text(harness, name, description, title)
            actual = adapter_path.read_text(encoding="utf-8")
            if actual != expected:
                fail(
                    f"{adapter_path.relative_to(ROOT)} is stale. "
                    "Run python scripts/sync_harness_adapters.py"
                )


def main() -> int:
    validate_docs()
    validate_manifests()
    validate_commands()
    validate_eval_fixtures()
    validate_skill_resources()
    validate_harness_adapters()
    validate_markdown_links()
    validate_reference_copies()
    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
