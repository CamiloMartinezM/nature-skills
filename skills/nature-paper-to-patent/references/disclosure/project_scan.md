# Project Document Scanning (Step 2)

## Goal

Scan by priority and extract **patentable** content. **Adjust the scan paths to the
current project structure.**

## Priority table

| Priority | Document type | What to look for |
|--------|----------|----------|
| 1 | Patent-related documents | Patent-point analyses, existing disclosures, filing recommendations, innovation summaries |
| 2 | Detailed design and solution documents | Detailed designs, solution discussions, flowcharts, complete processes, technical comparisons |
| 3 | Core implementation code | Algorithm and strategy implementations, business logic and flow orchestration, data processing and transformation, rule engines and decision logic, interface and integration design, state machines and scheduling, performance tuning and caching, security and access control (recognize flexibly by project domain) |
| 4 | System design documents | System designs, architecture notes, module decomposition, data and control flow |

## Scan target directory template

Fill in the project's actual directories when running:

```
[project root]/
├── [patent or document directory]/   ← patent-point analyses, disclosures, filing recommendations
├── [design document directory]/      ← detailed designs, solution discussions, flowcharts, comparisons
├── [code directory]/                 ← algorithms, business logic, rule engines, interfaces, scheduling
└── [root]/                           ← system design, architecture, modules and data flow
```

## Execution notes

- In a large repository, locate key files with search or semantic retrieval first, then
  read them closely.
- Record the **reference path or filename**, so the disclosure can say "see a certain
  design" in de-identified form.
- Wherever **`.docx` / `.pptx`** appear, you **must** convert them to Markdown first per
  the next section. Never skip them or scan only plain text and miss the Office files.

## Office documents (.docx / .pptx): convert before reading

**Formats**: the scripts support OOXML only (**`.docx` / `.pptx`**). Legacy **`.doc` /
`.ppt`** must be re-saved to the new format in Office or WPS before this flow.

The agent must **not** skip the project's Word and PowerPoint files just because plain
text is easier to read: **convert them to Markdown and include them in the scan**. Do not
scan only `.md` and source code.

1. **Discover**: `Glob` or list `*.docx` and `*.pptx` inside the scan directories,
   including subdirectories (for example `docs/sample_*.docx`).
2. **Convert (with this skill's scripts)**: run from the skill root, or give the script's
   absolute path (substitute the real paths):

   ```bash
   python3 scripts/disclosure/docx_to_md.py -i "<path>/<name>.docx" -o "<same dir or docs>/<name>.md"
   python3 scripts/disclosure/pptx_to_md.py -i "<path>/<name>.pptx" -o "<same dir or docs>/<name>.md"
   ```

   Requires `pip install -r requirements.txt`. A **`{md basename}_media/`** directory is
   written alongside the output holding the embedded images; **scan the generated `.md`
   body and its image references**.
3. **Read**: **`Read`** the newly generated `.md` (and glance at the `_media` filenames
   when you need them for de-identified references). Treat it **exactly like** the
   existing `.md` files and source code, and summarize it into the patent-point material table.
4. **Parsing focus**: tables, numbered lists, **each slide's title and body**, **the Word
   body outside tracked-changes regions**, and **speaker notes** (`pptx_to_md` writes them
   into a `**Notes**` subsection). All are sources of patentable description.

## Images and bare image directories (skip standalone image recognition)

- **Standalone `.png` / `.jpg` / `.webp` files** under directories such as
  **`sample_assets/`** are **not** something Step 2 must open, OCR, or describe one by one
  — especially when they duplicate images already embedded in Word or PowerPoint.
- **Exceptions**: the user names a specific image path, or an image does **not** appear in
  any converted Office file's `_media` directory and is clearly central to a patent point.
- After Office conversion, embedded images already appear as **`![](relative path)`**, so
  scanning the Markdown text is enough.
