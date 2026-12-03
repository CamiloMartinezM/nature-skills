# Reading workflow

Use steps 1-5 when creating a reader. For source-linked questions, go directly to step 6 and inspect the relevant source blocks; do not rebuild the artifact. For an explicit excerpt request, scope extraction and reconstruction to that excerpt.

## 1. Identify the source and paper type

The source-format fragment loaded for this job covers how to extract from the specific input. At a high level, also identify the paper type so you know how tightly to couple text, figures, and captions:

- discovery or mechanism paper
- methods or algorithm paper
- resource or dataset paper
- conference paper
- review or perspective

## 2. Build a full-document source map before writing the reader

If the user provides a full paper, process the entire document. Do not stop at the abstract, introduction, or a few representative pages unless the user explicitly asks for a preview.

Create stable IDs for source blocks:

- `S001`, `S002`, ... for body text
- `C001`, `C002`, ... for captions
- `F001`, `F002`, ... for figures
- `T001`, `T002`, ... for tables
- `E001`, `E002`, ... for display equations

For each block, capture: page number, block type, original text, reading-order index, nearby figure or table references, first substantive figure/table mention when applicable, and confidence level when extraction is uncertain. For equations, also capture the printed equation number (if any), normalized LaTeX, bounding box, and original-crop path when a visual fallback is needed.

Keep the source map stable so later questions can point back to the same IDs. For long papers, add a page index so the reader can jump across the whole document without losing location.

## 3. Reconstruct the text faithfully

Reconstruct every extractable substantive block with these rules:

- reproduce the paper's wording; repair only extraction damage such as words hyphenated across line breaks, broken reading order, and running headers, footers, or page numbers caught inside the text
- keep technical terms exactly as the paper writes them, including gene names, protein names, formulas, model names, and symbols
- keep citations, superscripts, subscripts, and numeric values unchanged
- do not paraphrase, condense, or merge blocks; do not collapse methods details into vague prose
- keep paragraph order and section order unless the user asks for restructuring
- mark uncertain text instead of guessing when OCR or layout extraction is weak
- keep the source's paragraph form; do not convert dense prose into bullet-point keywords
- do not silently skip Methods, limitations, data availability, code availability, competing interests, or extended captions
- if the paper is too long for one pass, write `paper.md` incrementally by page/section and mark pending blocks rather than switching to summary mode

Render inline expressions with `$...$` and display equations with `$$...$$`. Do not put equations in ordinary code spans or code fences. For low-confidence OCR, custom macros that the target renderer cannot support, or image-only formulae, follow `references/equation-handling.md`: show the original crop and an explicitly labelled best-effort transcription rather than raw or guessed LaTeX.

Build the Terminology Ledger (`../../../nature-shared/core/terminology-ledger.md`) as you read, recording each recurring term with its definition from the paper and any variant spellings. The ledger governs the reader's own glossary and notes; never normalize the paper's text to it.

## 4. Extract and place figures and tables near the relevant discussion

Crop each figure/table into `assets/` and place it near its first substantive mention, keeping the full caption attached. For the full placement and tight-crop rules, and the figure/table block shape, open `references/figure-extraction.md`.

## 5. Generate the Markdown file

Default output is a single full-paper `paper.md` file. It must include:

- metadata header
- a short page/section index
- page-level or section-level divisions for long papers
- the full reconstructed text of every extractable substantive block, each under its source anchor
- figure and table blocks placed near the relevant discussion
- rendered equation blocks with stable `E...` anchors and visible source locations
- a compact equation index when the paper contains three or more display equations
- source anchors on every substantive text, figure, caption, and table block
- a glossary of recurring technical terms with their definitions (from the Terminology Ledger)
- a short `critical reading notes` section only after the full-text body, not as a replacement for it
- short uncertainty notes only when extraction is weak

Do not add an interactive Q&A panel or follow-up widget in the Markdown deliverable. If a browser preview is explicitly requested, a companion `reader.html` can be generated as a secondary artifact, but the Markdown file remains the primary output.

Before delivery, run `scripts/validate_reader_math.py paper.md --source-map source_map.json`. Resolve every failure. Use `--strict` when preparing a reusable or published artifact.

## 6. Answer follow-up questions with source grounding

Answer questions from the relevant paper evidence. Reuse exact block IDs and page numbers from an existing reader; without one, cite verified source locations without inventing IDs. For the full grounding rules, open `references/grounding-rules.md`.
