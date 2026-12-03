# `nature-reader` Skill

`nature-reader` converts paper PDFs, DOIs, arXiv links, publisher HTML, or pasted text into traceable full-paper Markdown readers that keep the paper's full text, place figures and tables near the discussion, render equations, and carry a source map.

## What To Use It For

- Create full-paper Markdown readers that keep every paragraph of the source in its own wording.
- Insert figures and tables, with their full captions, near the first substantive discussion.
- Build page and source anchors for every paragraph, figure, and table.
- Render equations as Markdown math and assign a stable `E...` anchor to every display equation.
- Preserve original equation crops when a scanned or image-only expression cannot be transcribed reliably.
- Keep a glossary of the paper's recurring terms with their definitions.
- Extract reviewable reading materials from PDFs, HTML, or preprint text.
- Produce reading notes that can support later writing, presentations, or citation checks.

## Typical Requests

- "Turn this PDF into a full Markdown reader."
- "Rebuild this paper in Markdown with every figure placed near the text that discusses it, and add a reading note to each figure."
- "Use this DOI to get the paper content and generate a reader with a source map."

## What You Need To Provide

- PDF, DOI, arXiv link, publisher HTML, title, or pasted text.
- Output directory and whether image cropping is needed.
- Whether to include figures, tables, equation crops, reading notes, and critical reading notes.

## Outputs

- `paper.md`: full reading material.
- `source_map.json`: mapping for pages, text blocks, figures/tables, equations, and the term glossary.
- `reader_notes.md`: extraction decisions, terminology variants, uncertain content, and draft-mode gaps.
- `assets/`: figures, cropped images, and required attachments.
- `assets/equations/`: original crops for low-confidence or image-only equations when needed.

## Boundaries

- The default output is Markdown-centered; it does not generate an interactive Q&A panel by default.
- The reader reproduces the paper in the language it was written in; it does not summarize or rewrite it.
- Scanned PDFs, two-column ordering, or copyright-restricted full text may need additional human checking; image-only equations retain an original crop and an explicit transcription confidence.
- If full text cannot be legally obtained, the skill states the limitation and works from available abstract/metadata.

## Related Skills

- `nature-downloader`: legally obtain PDF or HTML full text first.
- `nature-paper2ppt`: turn reading materials into presentation slides.
- `nature-citation`: extract claims that need citation support.
