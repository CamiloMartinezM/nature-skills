---
name: nature-shared
description: Internal shared-reference support package for installed Nature Skills, including nature-writing, nature-polishing, nature-response, nature-reader, and nature-paper2ppt. Do not invoke it as a standalone user workflow. Load only the specific core or journal-format file requested by another Nature skill.
---

# Nature Shared References

Use this package only as a dependency of another installed Nature skill.

- Load the exact referenced file; do not preload the whole package.
- `manifest.yaml` is the index: it lists every shared file with the condition under which a
  skill loads it, and the quality tool below. The bullets here describe the same files.
- Treat `core/` and `journal-formats/` as shared definitions, not standalone workflows.
- Use `journal-formats/nature.md` only for the flagship journal Nature and
  `core/research-compliance.md` only when its specialist applicability gate is
  triggered.
- Use `journal-formats/nature-machine-intelligence.md` for exact NMI article
  types, limits, initial-submission files, data/code duties and production
  requirements; do not import flagship Nature or Nature Communications limits.
- Use `core/main-text-discipline.md` for result placement, main-text compression,
  revision accretion, caption/SI allocation, and claim-repetition checks.
- Use `core/nature-results-discussion.md` for corpus-derived Nature-style
  Results claim escalation, evidence-bound local interpretation, and Discussion
  synthesis; do not present it as official journal policy.
- Use `core/discussion-argument-language.md` for journal-general Discussion
  function sequencing, reverse-funnel control, evidence-calibrated modality,
  claim-specific limitations, and uncertainty-driven future work.
- Use `core/nature-introduction.md` for corpus-derived Nature-style problem
  funnels, exact knowledge gaps, literature tension, question-first novelty,
  and Introduction–Results alignment; do not present it as official journal
  policy.
- Use `core/nature-abstract.md` for corpus-derived Nature-style
  discovery-centred abstract compression, claim hierarchy, selective numeric
  support, and field-level payoff; do not present it as official journal policy.
- Use `core/consistency-sweep.md` to audit a whole manuscript, or one revised over several
  rounds, for drift: term variants, one quantity written in two units, numbers that no longer
  agree. Its checker is `scripts/check_consistency.py`; resolve that path from this package
  folder, not from the user's working directory.
- Use `core/terminology-ledger.md` to keep terms consistent across reading, polishing, writing
  and slides, and `core/paper-type-taxonomy.md` to classify the paper type before a writing or
  reader workflow.
- Use `core/ethics.md` for the shared ethics, authorship, disclosure and non-invention
  guardrails, and `core/reader-workflow.md` only when another Nature skill asks for the shared
  reader workflow.
- Use `journal-formats/nat-comms.md` for Nature Communications conventions.
- Return to the requesting skill for task logic, output format, and final QA.
