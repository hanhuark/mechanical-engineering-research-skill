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

Copilot supports repository instructions, agent instructions, prompt files, and custom agents. It does not need a duplicate of this skill suite. In a research project that contains a local copy or Git submodule of this repository, add a short `.github/copilot-instructions.md` file such as:

```markdown
For thermal-fluid mechanical-engineering research tasks, read and follow the
relevant skill under `path/to/mechanical-engineering-research-skill/skills/`.
Use `mechanical-engineering-research` for cross-cutting work and select the
focused skill for analysis, writing, proposals, data analysis, slides,
schematics, mentor review, or reviewer-author revision. Preserve evidence
status, physical validity, units, assumptions, and claim boundaries.
```

Use a path that actually exists in that project. Keep the Copilot instruction short; it should route the agent to the canonical skill rather than inject the full research workflow into unrelated coding tasks.

## Scope And Maintenance

- A native adapter is worthwhile when the harness discovers `SKILL.md` folders dynamically.
- A documentation-only integration is better when the harness uses repository instructions rather than portable skills.
- Before releasing adapter changes, run `python scripts\validate_repo.py` and `python -m unittest -v tests.test_skill_scripts`.

## Official Documentation

- [Google Antigravity Agent Skills](https://antigravity.google/docs/skills/)
- [Cursor Agent Skills](https://cursor.com/changelog/2-4)
- [OpenCode Skills](https://opencode.ai/docs/skills/)
- [GitHub Copilot Custom Instructions](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide)
