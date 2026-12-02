# Iteration Mode: Conversational Correction

## Execution gate

Same as `merger.md`: **`Read`** **`references/disclosure/iteration_context.md`** first, then
**Read** the current finalized draft and the correction intent. The corrected result must be
**saved as a new file** — **`{case-name}_{YYYYMMDDHHmmss}.md`** plus the matching `.docx`
(§7.3 point 5). **Never** overwrite the previous draft by default. **Never** fall back to a
full Step 3–4 patent-point analysis under an iteration intent without having merged or
corrected and written to disk, unless the user explicitly asks to redo the patent points.

## When it applies

The agent decides from the user's **intent**. When the user points at an **existing
disclosure** and reports an **error, a mismatch with the facts or parameters, a wording
problem, or a change of protection focus** ("this is wrong", "it does not match 3.5", "the
protection point should stress XXX"), **run this flow**. The user does **not** have to say
"iterate" or any other fixed word, and you do **not** need to ask whether to enter iteration
mode first.

## Steps

1. **Extract the corrections**: the specific chapter, the original problem, and what the user
   expects; quoting the user is fine.
2. **Classify**:
   - **Facts and technology**: flow, parameters, module relations → edit chapter three plus
     the related embodiments and 3.5.
   - **Symbol and formula conventions**: dimensions in superscripts (`^{cpu}`), overloaded
     symbols, mixed LaTeX delimiters, 3.5 not matching 3.4.1 → edit the **3.4.1 symbol
     table**, the affected formulas, the **3.5 symbol column**, and the chapter six
     embodiments, following **`disclosure_builder.md` §7.7** and the positive/negative
     examples in **`template_reference.md` §3.4.1**.
   - **Search and differentiation**: inaccurate prior-art or difference statements → edit
     chapter one, searching again if needed.
   - **Protection points and wording**: chapter four and five arguments → align with chapter
     three and remove contradictions.
3. **Apply the change**: produce the corrected full text, **write it to a new file**
   **`{case-name}_{YYYYMMDDHHmmss}.md`**, and generate the matching `.docx` through
   `mermaid_render.py` (§7.3 point 5). **Do not** rewrite unrelated chapters at length
   without cause, and **do not** overwrite the user's previous filename by default.
4. **Self-check**: run **8.2 and 8.3** from `disclosure_self_check.md`.
5. **Conversation log**: append to **`disclosure_revision_log.md`** in the case directory per the
   "revision conversation log" section of **`iteration_context.md`** (prefer
   **`scripts/disclosure/iteration_dialog_log.py --kind correct`**).

## Output (mandatory, never omit)

After delivering the corrected body (or stating the path it was written to), you **must**
append a separate section in the **same reply**, with the **fixed heading**:

## Correction summary (for the record)

Under it, give **2–5 complete sentences in English** covering: **what was changed**, **on
what basis**, and **whether it affects the protection points or the search**.
Failing to emit this section counts as not completing this prompt.

**Continuing to a finalized draft**: if this correction is **delivered to the user as a
finalized draft**, the **same reply** must **also** carry the "claim emphasis" prompt from
**`disclosure_builder.md` §7.6** after the section above (a one- or two-sentence short form is
fine). It must **not** go into the `.md` or `.docx` body, and you must **not** invent
"emphases" the finalized draft does not support (see §7.6 point 3).
