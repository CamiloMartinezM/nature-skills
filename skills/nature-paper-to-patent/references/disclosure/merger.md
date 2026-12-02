# Iteration Mode: Incremental Merge (Revisions and Additions)

## Execution gate (do this first; never skip)

1. **`Read`** **`references/disclosure/iteration_context.md`** (on an iteration, read the
   user's intent plus the path of the existing draft; **do not** skip the merge and run a
   patent-point analysis instead).
2. **`Read`** the **current finalized draft** `.md` the user gave you, plus any material
   attached this round.
3. **Write to disk**: the merged result goes into a **new file** named
   **`{case-name}_{YYYYMMDDHHmmss}.md`**, with a **matching** `.docx` produced through
   `mermaid_render.py` or an equivalent flow. See **`disclosure_builder.md` §7.3 point 5**.
   **Never overwrite** the previous delivery unless the user explicitly asks for it.

**Forbidden**: once the task is judged to be "iterating on an existing draft", running the
full Step 3–4 patent-point analysis, or vaguely "updating the patent analysis" **without**
writing the merged result to a **new timestamped file** in the user's case directory —
**unless** the user explicitly asks to re-mine or rewrite the patent points.

## When it applies

The agent decides from the user's **intent**. When new material is added on top of an
existing disclosure or the previous round's output (new documents, new code notes, pasted
fragments, extended chapters) and the work is mainly **merging into the existing
structure**, **run this flow**. A user who asks per **`disclosure_builder.md` §7.6** only
for **chapter-five claim-form strengthening**, having stated the emphasis, also comes
through here (with the merge scoped mainly to chapter five). The user does **not** have to
say "iterate" or any other fixed word, and you do **not** need to ask whether to enter
iteration mode first.

## Flow

1. **Identify the increment**: which chapters the new content mainly affects — background,
   1.1 prior art, 3.4 flow, embodiments, and so on.
2. **Non-destructive merge**: prefer **appending or locally rewriting**; do not overturn
   chapters the increment does not touch and the user did not ask to change.
3. **Search linkage**: if the increment changes the technical substance, decide whether a
   **supplementary search** is needed and update 1.1 and the differentiation argument.
4. **Consistency**: after merging, run the quick **8.2 and 8.3** checks from
   `disclosure_self_check.md`. When **3.4.1 formulas or 3.5 parameters** are involved,
   re-verify against **`disclosure_builder.md` §7.7** (symbol table, dimension subscripts,
   and the 3.5 symbol column all matching in form).
5. **Write to disk**: write the merged full text to **`{case-name}_{YYYYMMDDHHmmss}.md`**,
   then generate the matching `.docx` through `mermaid_render.py` (§7.3 point 5).
6. **Conversation log**: append to **`disclosure_revision_log.md`** in the case directory per the
   "revision conversation log" section of **`iteration_context.md`** (prefer
   **`scripts/disclosure/iteration_dialog_log.py --kind merge`**).

## Output (mandatory, never omit)

After delivering the revised body (or stating the path it was written to), you **must**
append a separate section in the **same reply**, with the **fixed heading**:

## Merge summary (for the record)

Under it, give **3–6 complete sentences in English** covering, in order: **which chapters
changed**, **why**, **whether the protection points or search conclusions are affected**,
and **whether the 8.2/8.3 checks were run**.
Failing to emit this section counts as not completing this prompt.

**Continuing to a finalized draft**: if this merge is **delivered to the user as a
finalized draft**, the **same reply** must **also** carry the "claim emphasis" prompt from
**`disclosure_builder.md` §7.6** after the section above (a short form is fine). It must
**not** go into the disclosure body, and the contrasting options offered **must** come from
arguments already in this draft — **never fabricated** (see §7.6 point 3).

## How this differs from correction

- **merger**: focused on **extending** with new material and new functionality.
- **correction_handler**: focused on fixing **errors, style problems, or mismatches with
  the facts** that the user points out.
