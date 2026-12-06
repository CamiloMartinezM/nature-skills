# Tools / Optional Scripts

## Contents

- [CNIPA gazette search (epub.cnipa.gov.cn, preferred for the Step 5 search)](#cnipa-gazette-search-epubcnipagovcn-preferred-for-the-step-5-search)
- [Office documents (Word / PowerPoint) into scannable text](#office-documents-word--powerpoint-into-scannable-text)
- [mermaid_render.py — mermaid diagrams → PNG + finalized Markdown + Word by default](#mermaid_renderpy--mermaid-diagrams--png--finalized-markdown--word-by-default)
- [math_render.py — LaTeX formulas → PNG](#math_renderpy--latex-formulas--png)
- [md_to_docx.py — Markdown → Word](#md_to_docxpy--markdown--word)
- [iteration_dialog_log.py — revision conversation log (for iterations)](#iteration_dialog_logpy--revision-conversation-log-for-iterations)
- [docx_to_md.py — Word → Markdown + image extraction](#docx_to_mdpy--word--markdown--image-extraction)
- [pptx_to_md.py — PowerPoint → Markdown + image extraction](#pptx_to_mdpy--powerpoint--markdown--image-extraction)
- [Adding further scripts](#adding-further-scripts)

This directory holds **repeatably runnable helper scripts**. `SKILL.md` and
`references/disclosure/` are authoritative for the skill's main flow; this directory
focuses on executable tooling such as format conversion.

## CNIPA gazette search (epub.cnipa.gov.cn, preferred for the Step 5 search)

| Script | Purpose |
|------|------|
| **`cnipa_epub_search.py`** | **(Step 5 preferred)** Fetch and parse in one step, **never writing result-page HTML to disk**. The **agent must call it several times per `prior_art_search.md`, one term per round, and merge the JSON itself**; given several terms in one command the script also loops and merges in-process (convenient for manual or local use). **stdout is a single `EPUB_HITS_JSON:` line**; the `EPUB_*` lines on stderr are **ASCII**. For UTF-8 and PowerShell, see the notes in this file. |
| **`cnipa_epub_crawler.py`** | Playwright fetch only, **saving** the result-page HTML by default; stdout also carries **`EPUB_HITS_JSON:`**. |
| **`cnipa_epub_parse.py`** | Parse already-saved HTML: `python scripts/disclosure/cnipa_epub_parse.py path/to/_last_result_xxx.html`. Fields include title, publication number, link, and **`abstract`** when present. |

Dependencies: `pip install -r scripts/disclosure/requirements-cnipa.txt` and
`python -m playwright install chromium`. Environment variables are documented in each
script's header. Result HTML lands in **`scripts/disclosure/_last_result_*.html`** by
default (already gitignored).

When the fetch fails or the parse finds no hits, the agent falls back to **WebSearch**
(Google Scholar / Google Patents) per **`references/disclosure/prior_art_search.md`**.

---

## Office documents (Word / PowerPoint) into scannable text

Use this skill's **`docx_to_md.py`** and **`pptx_to_md.py`** (pure Python plus the
repository-root `requirements.txt`); see the sections below. This matches the "tools and
data sources" table in `SKILL.md`.

## mermaid_render.py — mermaid diagrams → PNG + finalized Markdown + **Word by default**

Renders each fenced **mermaid** block (`` ```mermaid ``) to PNG through **`mmdc`**. The
output `.md` **keeps** the mermaid fenced source and appends
``<!-- ![diagram n](mermaid_figures/…) -->`` so **`md_to_docx.py`** can embed it in Word
(Word embeds **only** the PNG, never the mermaid code block). Both the **3.2 system block
diagram** and the **3.4 flowchart** use mermaid (`flowchart`, `subgraph`, and so on); the
disclosure body **no longer** needs a separate text diagram or PlantUML.

**Render-failure fallback**: when `mmdc` fails on one fence it **does not abort** — that
block **keeps** its original `` ```mermaid `` … `` ``` `` source while the other blocks
render normally. The finalized `.md` is still written and Word generation is **still
attempted** (an unrendered block appears in Word as a **Consolas code block**, matching
`md_to_docx` behaviour).

### Dependency: mermaid (needs Node.js + `mmdc`)

| Route | Install | Notes |
|------|------|------|
| **Local npm (recommended)** | **Node.js** plus `npm install` in this directory (see `package.json`) | Prefers `scripts/disclosure/node_modules/.bin/mmdc`, avoiding an npx fetch every run |
| **npx** | The script calls `npx -y @mermaid-js/mermaid-cli mmdc` when `npm install` has not been run | The first run can be slow |
| **Global npm** | `npm install -g @mermaid-js/mermaid-cli` | Puts `mmdc` on **PATH** |

The mermaid script looks in order for: `scripts/disclosure/node_modules/.bin/mmdc` →
`mmdc` on **PATH** → `npx`.

Word generation still needs `pip install -r requirements.txt` (unrelated to the table above).

**Recommended npm setup (local CLI)**:

```bash
cd tools
npm install
```

`package.json` already includes **`puppeteer`** (a peer of `@mermaid-js/mermaid-cli`).
**Puppeteer 23+** may not download a browser during `npm install`; if the self-check or
`mmdc` reports **Could not find Chrome**, run this inside **`scripts/disclosure/`**:

```bash
npx puppeteer browsers install chrome-headless-shell
```

(or pick `chrome` as the error suggests; see the [Puppeteer docs](https://pptr.dev/)).

### mermaid CLI and a manual test conversion

**`mermaid_render.py` matches 11.x**: on top of **`mmdc -i <.mmd> -o <.png> -b white`** it
adds **`-s 2 -w 1400 -H 1050`** by default (higher pixel density and viewport, so block
diagrams stay legible in Word). For more sharpness use **`--mmdc-scale 3`** (a larger PNG);
to approximate the old behaviour use **`--mmdc-scale 1 --mmdc-width 800 --mmdc-height 600`**.

If a command reads `npx -y @mermaid-js/mermaid-cli -i …`, the **`mmdc` subcommand is
missing** and the arguments shift. The correct form:

```bash
npx -y @mermaid-js/mermaid-cli mmdc -i sample.mmd -o sample.png -b white
```

Build a minimal `sample.mmd` (one line, `flowchart LR; A-->B`) and try converting it. A
PNG means **mmdc + Chrome** work; otherwise install the **`puppeteer` browser** as above.

### Usage

```bash
# Write the finalized .md and a matching .docx in the same directory (default);
# -o must be "case-name_YYYYMMDDHHmmss.md" (see references/disclosure/disclosure_builder.md §7.3 point 5)
python3 scripts/disclosure/mermaid_render.py -i draft.md -o "A method and system for XXX_20260408143025.md"

# Set the .docx path explicitly (the .md main name still needs the timestamp)
python3 scripts/disclosure/mermaid_render.py -i draft.md -o "out/A method and system for XXX_20260408143025.md" --docx "out/A method and system for XXX_20260408143025.docx"

# Markdown only, no Word
python3 scripts/disclosure/mermaid_render.py -i draft.md -o "A method and system for XXX_20260408143025.md" --no-docx

# Higher resolution (optional)
python3 scripts/disclosure/mermaid_render.py -i draft.md -o "…final.md" --mmdc-scale 3 --mmdc-width 1600 --mmdc-height 1200

# Choose the mermaid image subdirectory (relative to the output .md)
python3 scripts/disclosure/mermaid_render.py -i draft.md -o "out/A method and system for XXX_20260408143025.md" --assets-dir figures/mermaid
```

When **Word generation fails** (missing dependency, layout error, …) the script still exits
**0** — the Markdown succeeded — and stderr prints the **manual `md_to_docx.py` command** to
copy and run.

On Windows with Node installed but no `npm install`, the script calls
`npx -y @mermaid-js/mermaid-cli mmdc` (the first run can be slow).

### Contract with the disclosure

- The skill requires a finalized delivery of **both** Markdown and Word, with the **`-o`
  main filename containing `_{YYYYMMDDHHmmss}`** (`references/disclosure/disclosure_builder.md`
  §7.3 point 5, including the first finalization). The **3.2 block diagram** and **3.4
  flowchart** both use fenced mermaid; **never** ASCII flowcharts or block diagrams.
- Before handing to an attorney: one run of `mermaid_render.py` is enough (it calls
  `md_to_docx.py` by default). If Word fails, run `md_to_docx.py` manually as stderr instructs.

---

## math_render.py — LaTeX formulas → PNG

Renders **LaTeX formulas** in Markdown (`` $...$ `` / `` \(...\) `` inline; `` $$...$$ `` /
`` \[...\] `` display) to PNG with **matplotlib mathtext**. It **keeps the LaTeX source**
and writes image references into an HTML comment ``<!-- ![...](math_figures/...) -->`` (so
Markdown preview does not show the image) for **`md_to_docx.py`** to embed in Word.

**Mermaid diagrams**: `mermaid_render.py` **keeps** the `` ```mermaid `` source and appends
``<!-- ![diagram n](mermaid_figures/...) -->`` (the reference is hidden in preview; Word
still embeds a full-size image).

**mathtext compatibility**: before rendering it maps common LaTeX shorthands to mathtext
symbols (`\ge`→`\geq`, `\le`→`\leq`, `\land`→`\wedge`), **collapses line breaks inside a
display formula onto one line**, and turns `\tag{1}` into a trailing `(1)`. Formulas it
still cannot parse keep their source text.

**Failure fallback**: a formula that fails to render **does not abort** the run — it
**keeps its source** (`` $...$ `` or `` $$...$$ ``), and `md_to_docx` writes an unconverted
`` $$ `` block into Word as a **Consolas code block**.

**Word layout**: **all formula images** (inline and display, equation (1) and so on) embed at
a uniform height of about **0.17 inches**; **mermaid block diagrams and flowcharts** still
embed proportionally within a **5.5 × 8.2 inch** bound. Display PNGs render at the same font
size as inline (10.5pt) by default, so a display formula does not come out oversized.

### Dependencies

```bash
pip install -r requirements.txt   # includes matplotlib
```

### Usage

```bash
python3 scripts/disclosure/math_render.py -i draft.md -o draft_with_math.md
python3 scripts/disclosure/math_render.py -i draft.md -o out.md --assets-dir math_figures
```

Finalization pipeline: **`mermaid_render.py` runs the formulas first, then mermaid** by
default (`--no-math` skips it). Converting to Word on its own, **`md_to_docx.py` also
attempts formula rendering** (disable with `--no-math-render`).

---

## md_to_docx.py — Markdown → Word

Converts the disclosure Markdown to `.docx`, mapping **`#`–`######` onto Word's built-in
Heading 1–9**, with body text in Times New Roman 10.5pt, top-level headings in Arial and code
blocks in Consolas, ready to hand to an attorney or revise in Word.

**Diagrams**: the finalized document should use **`mermaid_render.py`** to convert mermaid to
PNG. If an individual block fell back to keeping its fence, this script writes the
**remaining** `` ```mermaid `` blocks into Word as **code blocks**. This script never calls
`mmdc`.

### Dependencies

```bash
pip install -r requirements.txt
```

The dependency is `python-docx` (see the repository-root `requirements.txt`).

### Usage

```bash
python3 scripts/disclosure/md_to_docx.py --input path/to/disclosure.md --output path/to/disclosure.docx
```

Images `![](relative/path.png)` resolve relative to the **Markdown file's directory** by
default; you can also set a root:

```bash
python3 scripts/disclosure/md_to_docx.py -i ./outputs/case/disclosure.md -o ./outputs/case/disclosure.docx --base-dir ./outputs/case
```

**Figures**: for PNG, GIF, and JPEG it reads the pixel dimensions and scales
**proportionally** within a default **max width 5.5" × max height 8.2"**, setting both
`width` and `height`. This stops a tall flowchart from being scaled on width alone and
**overflowing the text block**, which reads as cropped in print. Adjust for your paper
margins:

```bash
python3 scripts/disclosure/md_to_docx.py -i a.md -o a.docx --image-max-width-inches 6 --image-max-height-inches 9
```

Use the `scripts/disclosure/` path from the skill root; from another working directory, use
the script directory's absolute path.

### Supported Markdown subset

| Element | Behaviour |
|------|------|
| `#`–`######` | Word Heading 1–9 |
| Paragraphs | Body text, supporting `**bold**` and `` `inline code` ``. **Adjacent non-empty lines with no blank line between them each become their own paragraph**, so "(1)…(2)…" renders on separate lines |
| `-` / `*` lists | Bulleted list |
| `1.` lists | Numbered list |
| ` ``` ` fences | Monospace code block |
| `\| table \|` | Simple table (Table Grid); a `|` inside `` \(...\) ``, `` $...$ ``, `<!-- -->`, or an escaped `\|` is **not** treated as a column separator |
| `> ` | Left-indented quote |
| `---` and similar | Light horizontal rule |
| `![](path)` | Embedded image (the path must exist; scaled proportionally within the width/height bounds; formula images flow with the text) |
| `$` / `\(...\)` / `$$` / `\[...\]` LaTeX | **`math_render`** converts to PNG first by default (reference hidden in a comment); on failure the **source** goes into Word |

**Not fully supported**: complex nested lists, HTML blocks, **unrendered** mermaid fences
(they stay code blocks), footnotes, and task lists. Run **`mermaid_render.py`** before
finalizing; if you export PNGs with an external tool instead, write `![](...)` directly.

### Layout notes (md_to_docx)

- Depending on Word's UI language, "Heading 1" may display under a localized name; the style
  is still an outline-level heading usable by the navigation pane and a table-of-contents field.
- To apply a firm's fixed template (headers, different first page), apply the organization's
  `.dotx` after this script runs, or extend it to open the template with `python-docx` before writing.

---

## iteration_dialog_log.py — revision conversation log (for iterations)

After each **`merger.md` / `correction_handler.md`** delivery, append an entry to
**`disclosure_revision_log.md`** in the **case directory**: **local time and UTC**, a summary of the
user's instructions, this round's delivered filenames, and an excerpt of the merge or
correction summary. The rules are in **`references/disclosure/iteration_context.md`**.

**Dependencies**: standard library only.

```bash
python3 scripts/disclosure/iteration_dialog_log.py --case-dir outputs/some-case --kind merge \
  --user "Added scheduling-apparatus material, merged into chapter three" \
  --summary "Expanded 3.4 and updated the embodiments; protection-point wording unchanged." \
  --artifacts "A method and system for XXX_20260408143025.md,A method and system for XXX_20260408143025.docx"
```

- `--kind`: `merge` or `correct`.
- `--log-name`: optional, defaults to `disclosure_revision_log.md`, which is ASCII-only and
  so also suits an ASCII-only environment.
- When the script cannot run, the agent appends an entry by hand in the same structure.

---

## docx_to_md.py — Word → Markdown + image extraction

Converts **.docx** (Word, or WPS saved as docx) to **Markdown** and writes the document's
embedded images to disk, making it easier to **`Read` and scan in Step 2** than reading the
binary .docx directly. **Step 2** should convert **every** `.docx` in the scan tree and read
the resulting `.md`; see `references/disclosure/project_scan.md`.

### Dependencies

Shares the root `requirements.txt` with `md_to_docx` (`python-docx` plus **`mammoth`**).

```bash
pip install -r requirements.txt
```

### Usage

```bash
python3 scripts/disclosure/docx_to_md.py --input path/to/design-spec.docx --output outputs/case/design.md
```

- Default image directory: `outputs/case/design_media/`, referenced from the Markdown as
  `![](design_media/img_0001.png)`.
- Custom image directory:

```bash
python3 scripts/disclosure/docx_to_md.py -i ./raw/spec.docx -o ./knowledge/spec.md --media-dir ./knowledge/spec_assets
```

Conversion warnings (some styles, WMF images) go to **stderr**; a usable `.md` may still be produced.

### Limitations (mammoth)

- **`.docx`** (OOXML) only; legacy **`.doc`** is not supported.
- **Markdown output is marked deprecated on the mammoth side**, and complex layouts may fare
  worse than "export HTML, then convert to MD" — but it is generally enough for patent
  scanning. If the layout breaks badly, have the firm **save as PDF or plain text** and scan that.
- **WMF/EMF** and other Windows metafiles may need separate handling (see the
  [mammoth WMF recipe](https://github.com/mwilliamson/python-mammoth)).

Use the `scripts/disclosure/` path from the skill root; from another working directory, use
the script directory's absolute path. On Windows without `python3`, use `python`.

---

## pptx_to_md.py — PowerPoint → Markdown + image extraction

Exports **.pptx** / **.ppsx** to Markdown **slide by slide** and extracts the **embedded
bitmaps** (`PICTURE` shapes), making it easier to **`Read` and scan in Step 2**. **Step 2**
should convert **every** `.pptx` in the scan tree and read the resulting `.md`; see
`references/disclosure/project_scan.md`.

### Dependencies

**`python-pptx`** from the root `requirements.txt`.

```bash
pip install -r requirements.txt
```

### Usage

```bash
python3 scripts/disclosure/pptx_to_md.py --input path/to/review-deck.pptx --output outputs/case/review.md
```

- Default image directory: `outputs/case/review_media/`, with filenames like `slide03_img0001.png`.
- Custom image directory:

```bash
python3 scripts/disclosure/pptx_to_md.py -i ./raw/deck.pptx -o ./knowledge/deck.md --media-dir ./knowledge/deck_media
```

Each slide gets an `## Slide N` second-level heading followed by that slide's **text and
tables** (simplified to pipe tables) and its image references. **Speaker notes**, where
present, are appended to the slide as a `**Notes**` subsection.

### Limitations (python-pptx)

- **`.pptx` / `.ppsx`** (OOXML) only; **`.ppt`** is not supported — re-save it first.
- **Charts, SmartArt, and embedded OLE** objects that are not ordinary picture shapes are
  **not** rasterized to PNG automatically. Save them as images in PowerPoint, or export a PDF
  as supplementary material.
- Text is emitted in shape-traversal order, which can differ slightly from visual reading order.

Use the `scripts/disclosure/` path from the skill root; from another working directory, use
the script directory's absolute path. On Windows without `python3`, use `python`.

---

## Adding further scripts

- Word and PowerPoint conversion dependencies belong in `requirements.txt`.
- Add a row to the "tools and data sources" table in `SKILL.md` describing how to call it.
- Never commit secrets; use environment variables or the user's home directory for configuration.
