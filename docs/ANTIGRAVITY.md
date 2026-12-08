# Google Antigravity

Google Antigravity supports the open Agent Skills convention: a skill is a folder containing a `SKILL.md` file. This repository provides native Antigravity entrypoints for the full skill suite under [`.agents/skills/`](../.agents/skills/), which route to the canonical skill bundle in [`skills/`](../skills/).

## Use This Repository as a Workspace

Clone the repository and open its root as the Antigravity workspace:

```bash
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
cd mechanical-engineering-research-skill
```

Antigravity discovers repository skills under `.agents/skills/`. A relevant skill can then be selected automatically from a prompt or invoked explicitly, for example as `/mechanical-engineering-research` or `/research-writing-literature`.

This method is the best choice for contributors and users who want the repository's commands, examples, documentation, and later updates together.

## Add the Skill to an Existing Research Project

Copy the full canonical skill suite into the project's `.agents/skills/` directory:

```powershell
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
New-Item -ItemType Directory -Force .\YourResearchProject\.agents\skills | Out-Null
Copy-Item -Recurse .\mechanical-engineering-research-skill\skills\* `
  .\YourResearchProject\.agents\skills
```

The copied bundle is self-contained for its references, templates, and scripts. Repeat the copy or replace it from a fresh clone when you want to adopt a new release.

## Install Globally on One Workstation

For all local Antigravity workspaces, place the canonical suite at Antigravity's global skills location:

```powershell
git clone https://github.com/hanhuark/mechanical-engineering-research-skill.git
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse .\mechanical-engineering-research-skill\skills\* `
  "$env:USERPROFILE\.gemini\config\skills" -Force
```

For a remote Antigravity session, commit the project skill under `.agents/skills/` or upload the skill folder through Antigravity's personal-skill customization interface. A locally installed skill is not automatically available in a cloud session.

## Shared-Core Policy

The repository intentionally keeps one canonical skill suite. Harness adapters should contain only discovery or installation details. Engineering rules, technical-writing guidance, templates, references, and validation scripts belong in [`skills/`](../skills/), so corrections remain consistent across Codex, Claude Code, Antigravity, Cursor, and OpenCode.

See [Agent Harness Compatibility](HARNESS_COMPATIBILITY.md) for the shared-core policy and guidance for Cursor, OpenCode, and GitHub Copilot.

## References

- [Google Antigravity: Agent skills](https://antigravity.google/docs/skills/)
- [Google Antigravity: Remote agents](https://antigravity.google/docs/remote-agents/)
