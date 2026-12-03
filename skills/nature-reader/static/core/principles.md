# Core principles (reader)

Use this skill to turn a research paper into a complete Markdown reading artifact. The default output should read like a faithful, navigable edition of the paper, not a summary dump:

- keep the extractable prose, paragraph structure, and section flow
- reconstruct every substantive source block in full, in the paper's own wording
- extract figures and tables as assets and place them at the first substantive mention or interpretation point
- render equations as Markdown math with stable equation anchors; never expose bare LaTeX commands as ordinary prose
- keep the full caption text attached to each figure/table
- preserve stable page and block anchors for traceability
- write a complete `paper.md` by default, plus `source_map.json`, `reader_notes.md`, and `assets/`

This skill is for papers, preprints, and conference proceedings across disciplines. It is not limited to Nature-family journals. Honor an explicit request for a summary, excerpt, or source-linked answer at that scope; no separate summarization skill is required. Citation-only searches belong to the appropriate citation workflow.

## Non-negotiable defaults

When the user requests a reader, a full-text Markdown version of a paper, a close-reading edition, or invokes `nature-reader` without a narrower deliverable, produce a paragraph-level full-text reader by default. An explicit question, summary, or excerpt request takes precedence; do not expand it into full-paper processing.

Do not replace the reader with:

- a summary or paraphrase of the paper
- a paper review or critique without the source text
- figure captions without figure/table crops
- a list of key points detached from source locations
- only the abstract, introduction, or selected highlights

If constraints prevent full processing, still create a draft reader and clearly label missing pages, missing figures/tables, unreconstructed blocks, or low-confidence OCR/crops in `reader_notes.md`.

## Core principle

Reconstruct, do not rewrite. Reproduce each block in the paper's own words and preserve the paper's structure, evidence, hedging, terminology, equations, units, and citation markers. Repair only extraction damage, such as words split across line breaks, broken reading order, or math that lost its delimiters; never paraphrase, condense, or polish the prose. Keep the output in prose paragraphs unless the source itself is tabular or list-like. Do not collapse the paper into keyword bullets or slide-style notes.

Equations are first-class source blocks. Give every display equation an `E001`, `E002`, ... anchor and put valid inline math inside `$...$` or display math inside `$$...$$`. If the expression cannot be transcribed confidently, crop the original formula into `assets/equations/`, show that image in `paper.md`, and label any best-effort LaTeX as low confidence. Never guess missing symbols or leave commands such as `\\frac` and `\\sum` outside a math delimiter.

The reading file should help a reader move between:

- the paper's text
- source location
- figure or table evidence
- the definitions of recurring terms

Each substantive source block should have a stable anchor, a visible source pointer, and the reconstructed text:

```markdown
<a id="S001"></a>
**Source:** p.1 S001

[source paragraph, in the paper's own wording]
```

Text under a `**Source:**` line is the paper's own. Anything the reader adds, such as reading notes, orientation notes, or uncertainty notes, carries a bold label (`**Reading note:**`, `**Note:**`) so it is never mistaken for source text.

## Copyright caution

For copyrighted publisher PDFs, keep chat responses short and point to the local artifact. In local `paper.md`, reproduce the full text only for the user-provided source file or clearly lawful open-access content; avoid reproducing large copyrighted text directly in chat.

## Quality bar

Good output feels like a paper reader, not a raw text-extraction dump. It should let a reader:

- read the complete paper in clean Markdown
- see where a claim came from
- inspect the nearby figure or table
- read equations directly in the Markdown viewer or inspect the original crop when transcription is uncertain
- move through a complete Markdown file without losing source traceability
