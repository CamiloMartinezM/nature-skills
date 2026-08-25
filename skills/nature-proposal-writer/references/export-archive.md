# Export and archive

Formal export must create two files:

```text
exports/proposal_final.md     # archive / versioning / future reuse
exports/proposal_final.docx   # submission / supervisor circulation
```

Optional export:

```text
exports/proposal_final.pdf
```

**Generate .docx with the python-docx script, never with pandoc.** Pandoc emits crude .docx formatting (blue headings, no CJK font fallback, no paragraph formatting) and is not deliverable as-is. Use `scripts/build_proposal_docx.py`, which produces: Times New Roman 12pt with a CJK fallback face, headings in bold black, 1.5 line spacing, 1-inch margins on all sides, and 10pt gridded tables. Load `pdf` only when PDF is requested.

## Pre-delivery checks

- No unresolved TODOs
- No unsupported claims presented as facts
- Citation placeholders cleared or explicitly marked
- Figure/table numbering consistent
- Version name and date clear
- Target threshold reached or remaining risks reported

## docx formatting requirements

Pandoc's default output is crude; generate the submission version with python-docx:
- Title: centered, Times New Roman with CJK fallback, 18pt bold, black
- Heading 1/2/3: Times New Roman with CJK fallback, 16/14/12pt, bold, black
- Body: Times New Roman with CJK fallback, 12pt, 1.5 line spacing, no first-line indent
- Margins: 1 inch on all sides
- Tables: 10pt, Table Grid style
- Code blocks: Consolas 9pt

Reference script: `scripts/build_proposal_docx.py` (parses markdown -> formatted docx)

## Archive rule

Before writing to an external archive, vault, or synced folder, ask for explicit approval:

```text
Archive to <archive-root>/researchwrite/<project-slug>/?
```

Keep external archival outside the default pipeline unless the user explicitly requests it.
