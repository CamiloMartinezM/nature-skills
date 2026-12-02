# Pre-Generation Summary Preview (Step 6)

> The confirmation prompt is spoken to a Chinese-language user and stays in Chinese.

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
以上方向是否确认？确认后将按模版输出完整技术交底书，含 mermaid 系统框图与流程图（定稿时将转为 PNG 并同时交付 .md 与 .docx）。
```

## Do not write

The summary Markdown must **not** end with the skill's repository name, an `examples/`
path, or footers such as "teaching example", "fictional", or "constitutes no legal
commitment" — the same rule `disclosure_builder.md` applies to a finalized document.
