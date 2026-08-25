---
name: researchwrite
description: |
  Proposal-first scientific writing pipeline, installed under the compatibility trigger researchwrite and the repository package name nature-proposal-writer. Use for composing, revising, or auditing research proposals, opening reports, research plans, and evidence-grounded scientific writing. Three modes (compose/revise/hybrid) with a four-layer QA pipeline. Enforces evidence-before-prose, argument-before-sections, and contracts-before-paragraphs.
license: MIT
metadata:
  hermes:
    tags: [research, writing, proposal, revision, qa, multi-agent]
    related_skills: [brainstorming, professor, avoid-ai-writing, docx]
---

# researchwrite — proposal-first research writing pipeline

A research-writing state machine inspired by autonovel (state machine + scoring),
professor (dynamic specialists), brainstorming (intake questioning), and
anti-AI-writing (language cleanup). **This is not a generic "write my paper" prompt.**

`researchwrite` is the trigger name kept for compatibility with existing installs;
the repository directory is still `nature-proposal-writer`. Do not change the
frontmatter name without a migration plan. When you need to initialize templates,
conditionally load references, or run export scripts, read `manifest.yaml` first and
load only the paths matching the current condition.

## Core principles

1. **Evidence before prose** — establish or read `research_canon` and `evidence_table` before drafting
2. **Argument before sections** — finish `argument_map` before writing body text
3. **Contracts before paragraphs** — every section needs purpose / allowed claims / forbidden claims / inputs / validation
4. **Scope before completeness** — for staged writing, lock the stage boundary first
5. **Dynamic specialists, no fixed pool** — summon the matching specialist via `professor` by failure mode
6. **Content before language** — diagnose the scientific logic before any anti-slop or language polish
7. **Never auto-upgrade a fact** — never turn "may indicate" into "proves" without supporting evidence
8. **Deleting beats explaining** — when a claim is untenable, delete it. Keep the body clean and leave the explanation for the defence
9. **Stop when you should** — a plateau, a specialist conflict, or missing evidence is a reason to stop, not a reason to polish

## Mode dispatch

| Input | Mode |
|---|---|
| A topic, a direction, a vague idea | `compose` — load `references/compose-mode.md` |
| An existing paragraph, section, or complete proposal | `revise` — load `references/revise-mode.md` |
| An existing draft plus expansion, infill, or restructuring | `hybrid` — load `references/hybrid-mode.md` |

Infer the default mode when it is ambiguous. Ask the user only when the choice
changes the workflow.

## Project structure

**Working directory**: `<outputs>/researchwrite/<project-slug>/`

**Standard files**:

```
00_scope.md              writing-task boundary
01_research_canon.md     hard facts and constraints
02_evidence_table.md     claim -> evidence mapping
03_argument_map.md       argument architecture
04_section_contracts.md  per-section purpose / inputs / allowed & forbidden claims
05_style_guide.md        style, terminology, banned expressions
state.json               project state (mode, round, scores, technical_debts)
sources/                 user material, literature, data
drafts/                  drafts and per-section files
revision_briefs/         revision briefs
qa_logs/                 diagnosis, specialist review, anti-slop, and scoring records
exports/                 final output (.md + .docx)
```

When creating a project, take blank templates from `templates/` through the
`templates.on_demand` routing in `manifest.yaml`.
`references/worked-example-quaternary-proposal.md` gives a complete filled-in example
grounded in a general materials-science setting.

## Reference file index

Load references as the task needs them; never inject every file at once:

| Reference | Load when |
|---|---|
| `references/compose-mode.md` | mode = compose (9-step flow) |
| `references/revise-mode.md` | mode = revise (9-step flow) |
| `references/hybrid-mode.md` | mode = hybrid |
| `references/evaluation-rubric.md` | using the 8-dimension x 4-anchor scoring system |
| `references/research-anti-slop.md` | clearing templated and empty phrasing out of a proposal |
| `references/review-writing-style.md` | drafting or revising a review article |
| `references/stopping-rules.md` | deciding whether to iterate, split scope, or stop |
| `references/professor-dispatch.md` | dispatching dynamic specialists by failure mode |
| `references/foundation-files.md` | building or repairing the five foundation files |
| `references/project-structure.md` | initializing the project directory or maintaining `state.json` |
| `references/export-archive.md` | exporting and archiving `.md` / `.docx` |
| `references/partial-proposal-scope.md` | staged writing, guarding against scope creep |
| `references/ref-renumbering-cascade.md` | handling reference additions, removals, and number cascades |
| `references/review-paper-framework.md` | designing a review-paper framework |
| `references/review-critique-methodology.md` | building the critical analysis of a review |
| `references/validation-checklist.md` | auto-checking claims, citations, numbering, and reproducibility |
| `references/gpt-handoff-revision-brief.md` | producing a cross-agent revision handoff brief |
| `references/within-approved-proposal.md` | expanding text inside an already approved proposal |
| `references/worked-example-quaternary-proposal.md` | needing a complete foundation-file example |
| `references/de-commit-pattern.md` | evidence is insufficient and commitment strength must be lowered |

## Run deliverables

At the end of every run, output:

1. The current file path or the revised text
2. The current score or status
3. Remaining risks
4. One suggested next step

## QA Mode — the four-layer quality pipeline

Enter QA mode when the user says "review this passage", "run QA", "check the plan",
or "put it through the pipeline".

### Context tiers

| Tier | Applies to | Threshold |
|------|---------|------|
| `paper` | A manuscript for submission | 7.0 |
| `proposal` | A research plan or opening report | 7.0 |
| `internal` | An internal report or weekly update | 5.0 |
| `quick` | A fast skim | none |

### Pipeline order (content before language)

```
Gate 2: professor Convener (content layer)
  ├── paper       -> methodology specialist + domain specialist
  ├── proposal    -> feasibility specialist + novelty specialist
  └── review      -> coverage specialist + critical-depth specialist
  │
  ▼
Gate 1: avoid-ai-writing in detect-only mode
  │
  ▼
Gate 3: auto-validation (format and completeness layer)
  └── Does every claim carry a citation? Is the method reproducible? Is the numbering continuous?
  │
  ▼
Gate 4: score threshold (scored per dimension)
  ├── total >= threshold -> pass ✅
  └── total <  threshold -> targeted rollback on the low-scoring dimensions (at most 3 rounds)
```

**Gate 2 runs before Gate 1** — so a specialist does not send back sentences you have
already rewritten.

### How to use it

```
User: "Use researchwrite to review this discussion, paper tier"
  -> runs Gate 2 -> Gate 1 -> Gate 3 -> Gate 4
  -> returns a review report plus targeted revision suggestions

User: "Give this email a quick scan"
  -> runs the quick tier and flags only P0 problems
```

## Configuring your research domain

On first use, tell the agent your research background; it calls `professor` to build
domain-specialist knowledge. Specialist review in later writing is grounded in that domain.
