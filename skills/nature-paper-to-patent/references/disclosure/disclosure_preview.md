# Pre-Generation Summary Preview (Step 6)

## Purpose

Reduce rework before emitting the full long-form document: show a structured summary
first and ask the user to **confirm or adjust the direction**.

If the user explicitly asks to skip the preview, go straight to `disclosure_builder.md`
and generate the full text.

## The summary must contain

- The selected patent point's name (working title)
- The technical problem solved: 1–3 items, matching the prior-art shortcomings
- Core innovative modules or steps (3–6 items)
- One paragraph on how it differs from the **closest** prior art found in the search

## Optional confirmation prompt

```
Do you confirm the direction above? Once confirmed, I will output the full technical disclosure document from the template, including mermaid system block diagrams and flowcharts (converted to PNG at finalization, with both .md and .docx delivered).
```

## Do not write

The summary Markdown must **not** end with the skill's repository name, an `examples/`
path, or footers such as "teaching example", "fictional", or "constitutes no legal
commitment" — the same rule `disclosure_builder.md` applies to a finalized document.
