# Google Antigravity

Google Antigravity supports the open Agent Skills convention: a skill is a folder containing a `SKILL.md` file. This repository provides a native Antigravity entrypoint at [`.agents/skills/mechanical-engineering-research/SKILL.md`](../.agents/skills/mechanical-engineering-research/SKILL.md), which routes to the canonical skill bundle in [`skills/`](../skills/).

## Use This Repository as a Workspace

Clone the repository and open its root as the Antigravity workspace:

```bash
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
cd mechanical-engineering-research-skill
```

Antigravity discovers repository skills under `.agents/skills/`. The `mechanical-engineering-research` skill can then be selected automatically from a relevant prompt or invoked explicitly as `/mechanical-engineering-research`.

This method is the best choice for contributors and users who want the repository's commands, examples, documentation, and later updates together.

## Add the Skill to an Existing Research Project

Copy the canonical bundle into the project's `.agents/skills/` directory:

```powershell
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
Copy-Item -Recurse .\mechanical-engineering-research-skill\skills\mechanical-engineering-research `
  .\YourResearchProject\.agents\skills\mechanical-engineering-research
```

The copied bundle is self-contained for its references, templates, and scripts. Repeat the copy or replace it from a fresh clone when you want to adopt a new release.

## Install Globally on One Workstation

For all local Antigravity workspaces, place the canonical bundle at Antigravity's global skills location:

```powershell
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse .\mechanical-engineering-research-skill\skills\mechanical-engineering-research `
  "$env:USERPROFILE\.gemini\config\skills\mechanical-engineering-research" -Force
```

For a remote Antigravity session, commit the project skill under `.agents/skills/` or upload the skill folder through Antigravity's personal-skill customization interface. A locally installed skill is not automatically available in a cloud session.

## Shared-Core Policy

The repository intentionally keeps one canonical research skill. Harness adapters should contain only discovery or installation details. Engineering rules, technical-writing guidance, templates, references, and validation scripts belong in [`skills/mechanical-engineering-research/`](../skills/mechanical-engineering-research/), so corrections remain consistent across Codex, Claude Code, and Antigravity.

## References

- [Google Antigravity: Agent skills](https://antigravity.google/docs/skills/)
- [Google Antigravity: Remote agents](https://antigravity.google/docs/remote-agents/)
