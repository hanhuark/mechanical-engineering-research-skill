# MorphMind Integration

MorphMind lets you upload a reusable skill file to an AI specialist. This
repository provides an upload-ready, self-contained version of the thermal-fluid
research coordinator:

[MorphMind thermal-fluid research specialist](../integrations/morphmind/ME_RESEARCH_MORPHMIND_SKILL.md)

It is intentionally a compact specialist profile. The canonical skill suite in
the skills directory remains the complete and maintained source for Codex,
Claude Code, Gemini CLI, Cursor, OpenCode, and GitHub Copilot.

## Add It To A MorphMind Specialist

1. Download the upload-ready Markdown file from the repository.
2. Create a project and open the intended specialist's profile in MorphMind.
3. In **Skills**, choose the option to upload a skill file and select the
   downloaded Markdown file.
4. Add authorized project material as a separate knowledge source or chat
   attachment. Do not include credentials, student records, unpublished
   sponsor-restricted proposals, or other material whose cloud use is not
   authorized.
5. Begin with **Review Each Step** for a new workflow. Use automatic completion
   only for routine, low-risk steps that have been checked previously.

MorphMind's published documentation describes skills as uploaded instruction
files attached to a specialist; it does not document repository-native
discovery of a multi-file skill suite. The compact upload file therefore avoids
broken relative links and is the supported integration path.

## Recommended Specialist Role

Use a role such as:

> Thermal-fluid research collaborator: develops and reviews physically
> defensible experiments, models, analyses, research narratives, and figures.
> It checks assumptions, units, uncertainty, evidence, and reader clarity, and
> asks for a human decision when it cannot verify a claim.

Add specialist-specific project context separately: the system geometry,
materials and fluids, operating conditions, existing data, target venue or
sponsor, and the investigator's explicit constraints. The skill supplies
method; it must not be treated as a source of missing project facts.

## Limits

- The uploaded file does not execute code or replace source verification.
- A MorphMind result remains a proposed analysis or draft until the
  investigator checks it against the actual data, calculation, sources, and
  engineering boundary conditions.
- Re-upload the file after a release when you want a specialist to use updated
  guidance. MorphMind does not document automatic synchronization with this
  GitHub repository.

## Sources

- [MorphMind Specialist Skills](https://doc.morphmind.ai/learn/specialist-skills/)
- [MorphMind AgentLab use](https://doc.morphmind.ai/faq/using-agentlab/)
