# Agent Harness Compatibility

The canonical research guidance lives in [`skills/`](../skills/). Harness-specific files only help the host discover that guidance. Do not fork, paraphrase, or maintain separate copies of the engineering, writing, or research-workflow instructions.

## Native Skill Adapters

| Harness | Repository adapter | What to do |
| --- | --- | --- |
| OpenAI Codex | `.codex-plugin/` and `skills/` | Install the plugin or the focused skills described in the README. |
| Claude Code | `.claude-plugin/` and `skills/` | Launch Claude Code with `--plugin-dir` from the cloned repository. |
| Google Antigravity | `.agents/skills/` | Open the repository as a workspace. Antigravity discovers the adapter suite. |
| Cursor | `.cursor/skills/` | Open the repository as a workspace. Cursor discovers the adapter suite in Agent mode. |
| OpenCode | `.agents/skills/` | Open the repository as a workspace and invoke a relevant skill with `@skill-id` when needed. |

The `.agents/skills/` and `.cursor/skills/` folders are generated from `skills/` by:

```powershell
python scripts\sync_harness_adapters.py
```

Run the generator after adding or renaming a canonical skill. The repository validator detects a missing or stale adapter.

## Gemini CLI

Gemini CLI discovers the existing neutral adapter under the agents skills
directory. Open this repository as a workspace, then use the skill-list command
to confirm discovery and reload it after an update. For a global installation,
copy the canonical skill folders into the Gemini user skills directory; use the
canonical folders because they include references and supporting resources.

## MorphMind

MorphMind does not document automatic discovery of repository skill folders.
Upload the compact specialist profile in
[MORPHMIND.md](MORPHMIND.md) to the intended specialist instead. The profile
does not execute code and does not synchronize automatically. Review the
platform's current data-use terms before uploading unpublished or restricted
research material.

## Global Installation

For a global local installation, copy every canonical skill folder, not an adapter folder. The canonical folders contain the references, templates, and scripts the agent needs after discovery.

```powershell
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
$suite = ".\mechanical-engineering-research-skill\skills\*"

# Cursor
New-Item -ItemType Directory -Force "$env:USERPROFILE\.cursor\skills" | Out-Null
Copy-Item -Recurse $suite "$env:USERPROFILE\.cursor\skills" -Force

# OpenCode
New-Item -ItemType Directory -Force "$env:USERPROFILE\.config\opencode\skills" | Out-Null
Copy-Item -Recurse $suite "$env:USERPROFILE\.config\opencode\skills" -Force
```

For Google Antigravity, use the global install procedure in [ANTIGRAVITY.md](ANTIGRAVITY.md). In all cases, replace the copied suite from a fresh clone when you choose to update it.

## GitHub Copilot

Copilot can discover standard Agent Skills from the neutral agents skills
directory. In a research project that contains a local copy or Git submodule of
this repository, add a short Copilot instruction file only when an explicit
route to the canonical suite is useful:

```markdown
For thermal-fluid mechanical-engineering research tasks, read and follow the
relevant skill under `path/to/mechanical-engineering-research-skill/skills/`.
Use `mechanical-engineering-research` for cross-cutting work and select the
focused skill for analysis, data analysis, slides, or schematics. For
writing, proposals, mentor review, or reviewer-author revision, use the
companion technical-research-writing-skills suite. Preserve evidence
status, physical validity, units, assumptions, and claim boundaries.
```

Use a path that actually exists in that project. Keep the Copilot instruction short; it should route the agent to the canonical skill rather than inject the full research workflow into unrelated coding tasks.

## Scope And Maintenance

- A native adapter is worthwhile when the harness discovers `SKILL.md` folders dynamically.
- A documentation-only integration is better when the harness uses repository instructions rather than portable skills.
- Before releasing adapter changes, run `python scripts\validate_repo.py` and `python -m unittest -v tests.test_skill_scripts`.

## Official Documentation

- [Google Antigravity Agent Skills](https://antigravity.google/docs/skills/)
- [Gemini CLI Agent Skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/using-agent-skills.md)
- [Cursor Agent Skills](https://cursor.com/changelog/2-4)
- [OpenCode Skills](https://opencode.ai/docs/skills/)
- [GitHub Copilot Agent Skills](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
- [MorphMind Specialist Skills](https://doc.morphmind.ai/learn/specialist-skills/)
