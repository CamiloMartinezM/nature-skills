# Post-Generation Self-Check (Step 8, run internally)

The self-check results are used to **revise the body**. By default **no separate self-check report is emitted**; provide one only if the user asks. The checklist must **never** be written into the disclosure as a chapter.

## 8.1 Logic and closure

- [ ] Does the technical solution form a complete loop (detect → process → extend/output)?
- [ ] Are the relations between modules clear, and do upstream and downstream connect?
- [ ] Do branch samples (boundary samples, low-confidence samples, and so on) have an explicit handling path?
- [ ] Do dependencies (class centroids, dynamic thresholds, and so on) state where they come from?
- [ ] Does chapter five's "key technical points" echo chapter three's "system flow"? Chapter five is mainly a summary of the arguments; technical detail belongs in chapter three.

## 8.2 Formula and parameter consistency

**Mandatory in Step 8 when formulas are present**: beyond symbol conventions and cross-section consistency, **actively verify that the formulas are correct and that their logic matches the chapter three narrative** — the equivalent of a user asking you to check the formulas and their logic for errors and fix what you find. When you find a problem, **edit the draft directly**; do not merely tell the user to fix it themselves.

### Symbols and conventions

- [ ] **Symbol table (3.4.1)**: when the document contains formulas, is **3.4.1** present and does it **define the symbols first** (meaning, subscript, dimension)? Is every symbol in equation (1) and after defined in that table?
- [ ] **Dimension subscripts**: does any **superscript** denote a dimension — `^{cpu}`, `^{mem}`, `^{io}`? Convert those to **subscript + `\mathrm{}`** form: `b_{i,\mathrm{cpu}}`, `a_{j,\mathrm{mem}}` (see **`disclosure_builder.md` §7.7**).
- [ ] **Overloaded letters**: does one letter denote both a task-side and a node-side quantity? Split the symbols (task \(b\), node \(g\)).
- [ ] **Consistent formula expression**: is the same physical quantity **identical in form and meaning** across formulas and paragraphs (weight formula, adjustment coefficient, match score \(M_{ij}\), and so on)?
- [ ] **LaTeX conventions**: are inline and display delimiters consistent throughout (`\(...\)`/`\[...\]` or `$`/`$$`, one pair chosen)? Are display formulas on a single line where possible? Are render-fragile constructs such as `\text{and}` avoided?
- [ ] **3.5 against the symbol table**: is the 3.5 parameter table's "Symbol" column **character-for-character identical** to 3.4.1?
- [ ] **Threshold ranges**: consistent with the body (0.5–1.5, 0.8–1.2, and so on).
- [ ] **Parameter naming**: consistent throughout; no synonymous-but-differently-named variants.
- [ ] **Embodiment values**: correspond to the 3.5 key technical parameters without conflict.

### Formula correctness and logic (must verify)

- [ ] **Surface correctness**: is each equation free of obvious slips — operators, bracket pairing, misplaced sub/superscripts, symbols within one equation not matching the symbol table, missing or extra terms, wrong exponents or denominators?
- [ ] **Constraints and inequality direction**: do `\leq`/`\geq` and signs match the prose meaning (saturation, headroom, throttling interval, and so on)? Do multi-condition "and/or" cases match the branches in the 3.4 flow?
- [ ] **Formulas and flow are mutually derivable**: can the 3.4.1 main formulas (including equation (1)) and their derivatives be mapped step by step onto the **3.4 flow description** (steps S1–Sn) and the **3.3 module responsibilities**? Do scoring, reordering, throttling, and window aggregation described in prose all appear in the formulas, with **no** "one story in the text, another in the maths"?
- [ ] **Boundaries and special cases**: for an empty queue, a single node, a zero denominator, a missing metric, or reaching an upper/lower bound, do the formulas or the body give reasonable handling or explanation (at minimum, nothing contradicting the main formula)?
- [ ] **Dimensions and value ranges**: do the dimensions and ranges declared in the symbol table match how the formulas use them (weights positive, ratios in 0–1, counts non-negative integers)?
- [ ] **Revision linkage**: after correcting a formula or its logic, were the **3.4 prose**, **3.5 parameters**, **chapter six embodiments**, and the **3.4.1 symbol table** all updated together (see §7.7 cross-section consistency)?

## 8.3 Formatting and references

- [ ] **Iteration path**: if this round went through `merger.md` or `correction_handler.md`, does the reply contain **`## Merge summary (for the record)`** or **`## Correction summary (for the record)`**, at the length that prompt requires?
- [ ] **Revision conversation log**: has an entry been appended to **`disclosure_revision_log.md`** in the case directory (timestamp, summary of the user's instructions, this round's delivered filenames, summary excerpt)? See **`iteration_context.md`**.
- [ ] **Delivered filenames**: is every disclosure written to disk named **`{case-name}_{YYYYMMDDHHmmss}.md`** with a matching `.docx` (§7.3 point 5, covering **both the first finalization and iterations**), with no gratuitous overwriting of an older draft?
- [ ] **Block diagrams and flowcharts**: all fenced mermaid, converted to PNG for the finalized version through `mermaid_render.py`, with **no** ASCII flowcharts or block diagrams. The `.md` is delivered and the `.docx` is generated, or completed manually via `md_to_docx.py` as the tool prompts.
- [ ] Section cross-references: a phrase such as "see 3.4.1" must point at a section that exists.
- [ ] **1.1 prior art**: does every patent or paper listed under each direction carry a **reachable public URL consistent with its bibliographic data** (not invented)? Is it self-consistent with `prior_art_search.md` and the 1.1 search description? Does that search description **avoid** internal-process wording such as `cnipa_epub_search.py`, WebSearch, or fallbacks?
- [ ] **Search abstracts (CNIPA)**: for every entry in **`EPUB_HITS_JSON`** carrying a non-empty **`abstract`**, does 1.1's summary of that item's solution and limitations **reflect an understanding of the abstract** (not just the title, and not contradicting it)? For entries without an `abstract`, was understanding completed from another verifiable source along the search path, per `prior_art_search.md`?
- [ ] **Clean ending**: the body carries **no** skill repository name, `examples/` path, `disclosure_draft` path, or **meta footers** such as "teaching example", "fictional", or "constitutes no legal commitment" (delete any that appear).
- [ ] **Claim emphasis (conversation)**: does every reply that **delivers a finalized draft** carry the "optional next step" prompt from **`disclosure_builder.md` §7.6** (**in the conversation only**, never in the body)? Are the contrasting emphases **drawn from this draft and its settled arguments**, with **nothing fabricated**?

## Handling principle

When you find a problem, **revise the body directly** and then deliver.
**For formulas**: Step 8 must complete the §8.2 "formula correctness and logic" verification. Where there is an error, fix the formula and revise the related chapters together. **Do not** merely report the problem to the user without editing the draft — unless a necessary technical fact is missing and the correct form cannot be inferred from the body and the source material.
