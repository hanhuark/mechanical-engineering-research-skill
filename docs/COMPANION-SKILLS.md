# Companion Skill Ecosystem

The Thermal-Fluid Research Workflow Plugin is the domain-judgment layer for
mechanical-engineering research. It can work alongside other skill libraries;
it does not copy them, silently install them, or surrender engineering
judgment to them.

Use this catalog to select an optional companion only when its specialized
capability materially improves the task. Read the companion's current
documentation, license, and security guidance before installation. A
third-party skill may contain executable code, invoke external services, or
change over time. Do not provide it with unpublished data, proposals, student
records, credentials, or sponsor-restricted material unless the data rights and
its behavior have been reviewed.

## Routing Rule

1. Start with mechanical-engineering-research for the engineering question,
   evidence map, physical assumptions, and final claim audit.
2. Add at most one companion library for a distinct capability that the local
   skill suite does not already cover well.
3. Keep this suite responsible for system boundaries, units, validity ranges,
   uncertainty, correlation and CFD applicability, physics-based explanation,
   and reader-first technical writing.
4. Treat every output from a companion as a draft, lead, tool result, or
   proposed workflow until it has been checked against sources, data, and the
   actual engineering problem.

## Recommended Companions

| Library | Strongest use with this plugin | Use it as | Do not use it as |
| --- | --- | --- | --- |
| [K-Dense Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Package-specific scientific computing, research databases, and disciplines outside thermal fluids | A focused tool or data-source guide when the requested package, database, or scientific method is absent here | A substitute for thermal-fluid assumptions, experimental validity, or a source check |
| [Academic Research Skills](https://github.com/imbad0202/academic-research-skills) | Human-gated end-to-end academic workflow, literature and citation checks, and manuscript/revision scaffolding | The process scaffold for a substantial paper, review, or revision | A replacement for this suite's physical judgment or the author's technical decisions |
| [ARIS: Auto Claude Code Research in Sleep](https://github.com/wanshuiyin/auto-claude-code-research-in-sleep) | Long-running, file-backed research execution with an independent review loop | An opt-in execution and review framework for a reproducible project with clear stop conditions | Unattended research, automatic submission, or access to confidential material |
| [Orchestra AI Research Skills](https://github.com/orchestra-research/AI-research-SKILLs) | AI/ML research engineering: training, evaluation, inference, agents, RAG, and MLOps | A specialist implementation guide when the research contribution is an AI method or system | A general mechanical-engineering workflow; its stated focus is the AI/ML research lifecycle |
| [Nature Skills](https://github.com/Yuan1z0825/nature-skills) | Broad multilingual research workflow discovery and selected research communication utilities | An optional discovery source after reviewing each selected skill and its dependencies | A blanket installation or a basis for claims of Nature-style quality |

## Practical Recipes

### Thermal-fluid paper or proposal

Use **Academic Research Skills** as the workflow scaffold, then apply
mechanical-engineering-research to the claim-evidence map, literature
synthesis, methods, results, figures, and final engineering audit. Use the
author-guided writing and anti-formulaic references in the companion
[Scientific Writing Skills](https://github.com/hanhuark/scientific-writing-skills)
plugin for the final reader-first revision.

### AI/ML method for thermal systems

Use **Orchestra AI Research Skills** or a focused **Scientific Agent Skills**
guide for model implementation and evaluation. Apply this suite's
ai-tools-thermal-fluids.md, model-credibility checks, and
research-data-analysis skill before interpreting performance as a physical or
engineering conclusion.

### Long-running computational study

Use **ARIS** only with an explicit research question, bounded compute and cost,
versioned inputs, a baseline case, checkpointed outputs, and a human decision
at each claim-changing milestone. Preserve the project's own repository and
lab notebook as the record of what actually ran.

### New scientific package or database

Consult **Scientific Agent Skills** for the package- or source-specific
procedure. Then document the package version, inputs, transformations,
validation checks, and limitations in the project itself. A skill description
is never evidence that an output is correct.

## Integration Boundaries

- This plugin links to external projects; it does not redistribute their
  instructions, code, data, or branding. Their licenses govern any separate
  installation and use.
- External workflow terminology is translated into the local evidence classes:
  measured, reported, simulated, derived, assumed, inferred, illustrative,
  screening-level, proposed, or independently validated.
- The investigator remains responsible for authorship, citations, data rights,
  scientific claims, and decisions.
- A companion is optional. For routine thermal-fluid analysis, writing,
  proposal development, plotting, schematics, and mentoring, prefer the
  smallest relevant skill from this suite.

## Local routing

The [coordinator's routing guide](../skills/mechanical-engineering-research/references/companion-skills.md#optional-local-guidance) lists supported hosts, exact task triggers, native fallbacks and opt-in instructions. A registry entry alone never enables a provider. Avoid bulk installs into a shared skills directory. Different projects can publish a skill under the same name.
