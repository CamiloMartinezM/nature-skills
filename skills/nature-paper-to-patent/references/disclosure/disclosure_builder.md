# Technical Disclosure Generation Template (Step 7)

> The disclosure itself is an English document. The strings quoted in this file —
> chapter headings, the header template, and the notes text — are the literal content
> of the deliverable and must be emitted verbatim. If the user needs a Chinese-language
> filing for CNIPA, write the same structure in Simplified Chinese.

## Contents

- [7.1 Chapter structure](#71-chapter-structure)
- [7.2 Document header template](#72-document-header-template)
- [7.3 Output file naming (user output directory, mandatory)](#73-output-file-naming-user-output-directory-mandatory)
- [7.4 System block diagrams and flowcharts](#74-system-block-diagrams-and-flowcharts)
- [7.5 De-identification requirements](#75-de-identification-requirements)
- [7.7 Symbol and formula conventions (mandatory)](#77-symbol-and-formula-conventions-mandatory)
- [Final delivery: Markdown + Word (mandatory)](#final-delivery-markdown--word-mandatory)
- [7.6 Delivery reply: claim-emphasis prompt (interactive, mandatory)](#76-delivery-reply-claim-emphasis-prompt-interactive-mandatory)

Detailed chapter examples and **mermaid** diagram templates live in
**`template_reference.md`** in this directory.

## 7.1 Chapter structure

```
1. Notes
2. 1. Technical background: the closest prior art and its shortcomings
   - 1.1 Prior art (grouped by technical direction, including patent search results)
   - 1.2 Shortcomings of the prior art
3. 2. The technical problem the invention solves
4. 3. Detailed description of the technical solution
   - 3.1 Background
   - 3.2 System block diagram (**mermaid**, e.g. `flowchart` + `subgraph` layering; converted to PNG by the tool before delivery; **no** ASCII text block diagram)
   - 3.3 Module functions (focused on roles and relations, not inputs and outputs)
   - 3.4 System flow (**mermaid flowchart**, converted to PNG by the tool before delivery; **no** ASCII text/arrow flowchart)
   - 3.4.1 Symbols and formulas (**required** whenever formulas or formal variables appear; symbol and variable definitions **must** come first, then the formulas; conventions in **§7.7** and **`template_reference.md` §3.4.1**)
   - 3.5 Key technical parameters (the parameter table's "Symbol" column **identical in form** to 3.4.1)
5. 4. Advantages over the prior art
6. 5. Key technical points and points to protect
7. 6. Other (embodiments, technical effects, example parameters)
```

**Hard requirement for chapter 1.1**: every prior-art item listed under "grouped by
technical direction" (patent or paper) must carry a **verified public source URL**, at
the end of the entry or in the table (conventions and examples in
`prior_art_search.md` and `template_reference.md` §1.1). When the CNIPA search
(`EPUB_HITS_JSON`) returns a **non-empty `abstract`** for that patent, the "technical
solution / application / limitation" statements in the text **must be grounded in that
abstract** — digested and rewritten, never pasted wholesale. Statements that plainly
contradict the abstract, or that invent content the abstract does not support, are
forbidden. See the "`abstract` is mandatory" section of **`prior_art_search.md`**.

**Do not emit**: the disclosure body must **not** contain a self-check section — no
checklist tables, no status-symbol columns. Self-checking is described in
`disclosure_self_check.md`, runs **internally**, and never reaches the delivered text.

**No repository or skill footers**: the delivered Markdown must **not** end with any
note pointing at this skill or an example repository — no "this file is a teaching
example in the `patent-disclosure-skill` repository", no "constitutes no legal or
technical commitment", no "fictional teaching material", no "see `examples/`". The body
**ends at chapter six**; do not append an italic disclaimer or a repository byline.

## 7.2 Document header template

```markdown
# Technical Disclosure Document

**Case name**: [To be filled] A method and system for XXX

**Technical contact**:
- Name: [To be filled]
- Phone: [To be filled]
- Email: [To be filled]

**Patent type**: Invention

---

## Notes

(1) The disclosure must be understandable to the patent attorney; the background art and the detailed technical solution in particular must be written comprehensively, clearly, and completely;
(2) The degree of technical disclosure is measured by whether a person of ordinary skill in the art could implement it without creative effort.
(3) When communicating with the attorney, answer and carefully explain the technical questions the attorney asks, and supplement the corresponding technical material correctly and promptly as requested.
```

## 7.3 Output file naming (user output directory, mandatory)

When writing the disclosure **Markdown / Word** into the user's directory (for example
`outputs/{case-id}/`), the **main filename must reflect the "Case name" in
the body**, and **every finalized file delivered to disk must carry a timestamp suffix**
(point 5 below). Avoid undifferentiated fixed names such as always writing
`disclosure_draft.md`.

1. **Extract**: take the full invention name from the `**Case name**:` line; strip
   placeholders (`[To be filled]`, in square or any other brackets) and leading/trailing whitespace.
2. **Normalize**: remove or replace the Windows-illegal characters `\ / : * ? " < > |`
   and any newlines; collapse runs of spaces to one, or drop them (a title in
   Simplified Chinese generally needs no spaces).
3. **Length**: keep the filename (without extension) to **≤ 80 characters**; if it is
   longer, **truncate** to roughly 80 while preserving a complete meaning (cut before a
   closing phrase such as "and system"). Never substitute a meaningless random string.
4. **Finalization command**: `mermaid_render.py`'s `-o` / `--docx` must use the **same
   main filename**, and that name **must satisfy point 5** (case name + `_` + a 14-digit
   timestamp). Example, with the case name already normalized and truncated:

   `python3 scripts/disclosure/mermaid_render.py -i "…draft.md" -o "Batch task scheduling method using resource profiles and rate-limited requeuing_20260408143025.md"`

   A matching `.docx` is generated in the same directory by default. Intermediate
   working drafts (for your own use, not delivered) may use any filename, but the
   **final delivery** must never omit the timestamp.

5. **Timestamp suffix (mandatory for every delivered file)**: any technical disclosure
   **`.md` / `.docx`** written to the user's output directory **as a delivery** must use
   the main filename **`{normalized case name per §7.3}_{YYYYMMDDHHmmss}.md`** plus the
   matching **`.docx`**.
   - The **same rule** applies to the **first finalization** and to every **merge or
     correction iteration**. Each delivery takes the **local time at the moment of
     writing** as 14 digits (two each for year, month, day, hour, minute, second — for
     example `20260408143025`).
   - **Never overwrite** an existing delivered file; a new delivery means a **new
     timestamp** and a new filename. Honour an explicit user request to overwrite a
     specific path.
   - **`mermaid_render.py`**'s `-o` and optional `--docx` must match that main name.
   - **Exception**: honour a filename the user specifies in writing (keeping the
     timestamp is still recommended, to avoid confusion).

Use this naming **at the moment you write to disk**, and state the path in your reply so
the user can match the title against the file.

## 7.4 System block diagrams and flowcharts

- Both **system block diagrams and flowcharts** use **fenced mermaid** only (rendered
  locally through `mmdc`, with no dependency on an external PlantUML service). The PNG
  is authoritative in Word; **no** ASCII text diagram is needed alongside it.
- Keep mermaid node labels short (plain text or numbers) and avoid ①②③. You may add a
  short "flow description" paragraph summarizing the steps, but **never** substitute
  ASCII box-and-arrow art for the diagram.

## 7.5 De-identification requirements

| Type | How to de-identify | Example |
|------|----------|------|
| Business or industry | Abstract to a generic description | "XX inspection" → "a multi-label classification scenario" |
| Specific categories | Replace with A, B, C | "category 1, category 2" → "class A, class B, class C" |
| Specific values | Give a range or an illustrative figure | "N people per day" → "a certain daily scale" |
| Company or product | Never name them | Delete, or replace with "a certain system" |

## 7.7 Symbol and formula conventions (mandatory)

Follow these when writing **3.4.1**, **3.5**, and any passage containing LaTeX.
Positive/negative examples and a symbol-table example are in
**`template_reference.md` §3.4.1**.

### The symbol table comes first

- Before writing **3.4.1**, or any LaTeX elsewhere, **define symbols and variables
  first** (optionally grouped as (1) task/object subscripts, (2) node/environment
  subscripts, (3) scalars and vectors). Each entry needs at least: **symbol, meaning,
  subscript meaning** (for example \(i\)=task, \(j\)=node), **and dimension or value range**.
- Symbols appearing later in formulas, the **3.5 parameter table**, and the **chapter six
  embodiments** must be **identical in form and meaning** to the symbol table.
- **No letter may carry two meanings**: if task-side weight uses \(b\), node-side
  saturation must use a different letter such as \(g\) or \(h\). Never let task and node
  share \(b\) for different physical quantities.

### Subscripts and superscripts

- **Resource dimension and type labels** (cpu, mem, io, peak, …) always go in the
  **subscript**, with the dimension name upright — `\mathrm{cpu}`, `\mathrm{mem}` — as in
  `b_{i,\mathrm{cpu}}` and `a_{j,\mathrm{mem}}`.
- **Never** use `^{cpu}`, `^{mem}`, `^{io}` and similar **superscripts** for a dimension
  or field name: they read as exponents and do not match usual patent-body practice.
- **Superscripts are only for** powers, transposes, indices, and prime-style marks;
  **subscripts carry** object numbering and dimension labels.

### LaTeX delimiters and style (consistent throughout)

- **Inline formulas**: pick **`\(...\)`** or **`$...$`** for the whole document; **never mix**.
- **Display formulas**: pick **`\[...\]`** or **`$$...$$`** for the whole document; **never mix**.
- Prefer `\leq` and `\geq` for comparisons (the finalization tool also accepts
  `\le`/`\ge`, but the body should use `\leq`/`\geq`).
- Keep display formulas **on a single line** where possible. When numbering is needed, use
  `\tag{1}` or write "Equation (1)" in the body — **pick one** and stay consistent.
- Put logical connectives ("and", "or") in the **prose outside** the formula. If one must
  go inside, use `\land`/`\lor` and **avoid** complex text commands such as `\text{and}`,
  which often fail to render at finalization.

### Cross-section consistency

- The **3.4.1 symbol table**, the first defining equation in the body, the **3.5 "Symbol"
  column**, and the **chapter six embodiments** must all be **character-for-character identical**.
- When you change a symbol anywhere, re-check all four places plus the prose in 3.3 and 3.4
  that names the same variable.

---

## Final delivery: Markdown + Word (mandatory)

**Versioning and overwrites**: every delivery is written with the **case name plus
timestamp** from **§7.3 point 5**, so multiple files in one directory are the version
history. Keeping manual snapshots in `versions/` is **optional**, not required.

Deliver **both**:

1. **Markdown**: the finalized `.md` **keeps** the `` ```mermaid `` fenced source and
   carries `` <!-- ![diagram](…png) --> `` comment references (generated by `mermaid_render.py`).
2. **Word**: run `md_to_docx.py` on that file, or use the single command:

`python3 scripts/disclosure/mermaid_render.py -i <draft-with-diagrams.md> -o "<case-name_YYYYMMDDHHmmss>.md"`
(generates the **matching** `.docx` in the same directory by default; `--docx` sets a
path, `--no-docx` skips Word. When Word generation fails, the terminal prints the manual
command.)

(Mermaid needs Node and `mmdc`; see `references/disclosure/tooling.md` for
`pip install -r requirements.txt`.)

## 7.6 Delivery reply: claim-emphasis prompt (interactive, mandatory)

Every time you **deliver** a finalized output of this skill to the user (having stated the
**`{case-name}_{YYYYMMDDHHmmss}.md` / `.docx` paths**), **append** to the **same chat reply**
a short interactive prompt that is **purely optional for the user**. It must **never** be
written into the disclosure body, and never appear in the `.md` or `.docx`.

**Make these points clear:**

1. If the user wants **chapter five ("Key technical points and points to protect")** strengthened toward the
   conventions of **claim drafting**, they can **state the emphasis in one sentence**.
2. How you will follow up: the agent **`Read`s** **`iteration_context.md`**, then merges per
   **`merger.md`** using **the current delivered draft as the baseline**, saves a **new
   timestamped** **`.md` / `.docx`** (§7.3 point 5), and maintains **`disclosure_revision_log.md`**.
3. **Never invent an emphasis**: the "two contrastable emphases" you offer **must** be
   derivable from the **current finalized draft and the upstream material already used** —
   the Step 2 scanned documents, the Step 3–4 patent points, and the **technical solutions
   and protection points already written in chapters three to five**. Do **not** fabricate
   scenarios, modules, or industry terms this case never touched, just to have something to
   offer. If the document has only one clear line of protection, **summarize that line
   faithfully** and ask whether to shift the **drafting emphasis** — more "method / system /
   process step" or more "apparatus / module" — still corresponding to structures already in
   the text, adding no new technical facts.
4. Given the point above, you may offer **two contrastable emphases**, phrased as an
   **excerpt or summary of concepts already in the body** rather than a generic example.
   A usable sentence pattern:

> If you would like the claims or protection points to lean more toward "……" or more toward
> "……" (**both must be consistent with the technical route and protection points this draft
> already sets out; this is only a choice of drafting form or emphasis**), tell me the
> emphasis and I can save another version per **`iteration_context.md`** and **`merger.md`**,
> **strengthening chapter five toward claim-drafting form** (with no new material, other
> chapters keep their existing conclusions as far as consistency allows).

**Merge and correction iterations** that deliver another finalized draft **must still** carry
the same kind of prompt. It may shrink to one or two sentences, but must keep at least one of
the three elements — "chapter five", "new timestamp", "iteration_context + merger" — or an
equivalent statement, and must **still respect the no-fabrication rule**.
