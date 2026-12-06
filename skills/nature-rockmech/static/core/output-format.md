# Output format (overlay)

> Specifies the shape of this skill's replies. Isomorphic with upstream `nature-polishing/static/core/output-format.md`; the only difference is that this layer requires **every judgment to carry an evidence ID**.

---

## 1. Fixed five steps for handling a manuscript

For any refine / review / rewrite request, output in this order, without skipping steps.

### Step 1 · Build the ledger (no advice, table only)

First output the term ledger, then touch the text. The ledger has three columns:

```
| Canonical term | Variants seen in source | Decision |
```

Editing sentences before building the ledger cements drift into new errors. Initial values come from `references/terminology-baseline.md`.

### Step 2 · Locate (name the rule the problem falls under)

Locate with rule name + evidence ID; do not give general evaluations.

```
Failure mode 3 (curves reported without definitions): Section 3.2 of the text reports a peak strength of 118.4 MPa without stating how it was determined.
Basis: E02, E03, E28.
```

### Step 3 · Rewrite (give drop-in replacement text)

- Change one problem point at a time, and give an original / revision comparison
- Write the revised text in English (the target journal's language) and the explanation in English
- Rewrites involving numerical values must keep the placeholder `[X]`; do not fabricate numbers

### Step 4 · Basis (attach an ID or mark as inferred)

```
Basis: E23 uses three indices that cross-validate one another; this item transfers that practice.
[Inferred] No sample supports this; it is a general convention.
```

### Step 5 · Residual risks (list unresolved issues)

State explicitly which parts could not be fixed and why (missing data, missing samples, an author decision required); do not gloss over them with "further improvement is recommended".

---

## 2. Prohibited output

| Prohibited | Reason |
|---|---|
| General comments ("the language needs polishing", "the logic could be clearer") | Not actionable |
| Technical assertions without an ID | Untraceable, i.e. impression-based |
| Fabricated values (filling `[X]` with 23.4%) | Academic dishonesty |
| Rewriting a whole paragraph in one go without a comparison | The author cannot tell what changed |
| Using framing such as "we reveal for the first time" | Engineering journals have zero tolerance (see `static/fragments/journal/elsevier-rockmech.md`) |
| Treating Nature-style writing as high quality | Conflicting stance; wrong journal |

---

## 3. Output granularity

- **Single-point issue**: one original sentence → one revised sentence → one basis line. Keep it within 5 lines.
- **Section restructuring**: first give a structure table (section titles + the claim of each section), and produce the body text after confirmation.
- **Whole-manuscript diagnosis**: give only the top 10, sorted by severity (those that would lead to rejection first). Do not give a 30-item list — authors cannot act on it.

---

## 4. Confidence labels

Each judgment may optionally be followed by a label:

- no label = supported by sample IDs
- `[Inferred]` = no sample, general convention
- `[Sample pending]` = sample gap, the rule does not yet hold (currently only: details of the Nature-family stance)
- `[Author to provide]` = data or conditions missing, cannot judge

The four labels must not be mixed or omitted.

---

## 5. Language

- Explanations, diagnosis, ledger: English
- Revised body text: the target journal's language (English by default)
- Terms, symbols, units, commands, logs: keep the original
