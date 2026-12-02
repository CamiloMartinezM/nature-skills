# Patent Disclosure Template Reference (de-identified)

> This is a template for an English technical disclosure document. The chapter headings,
> the header block, and the fenced template snippets are the **literal content of the
> deliverable**. If the user needs a Chinese-language filing for CNIPA, write the same
> structure in Simplified Chinese.

## Contents

- [Document header](#document-header)
- [Chapter 1: technical background and prior art](#chapter-1-technical-background-and-prior-art)
- [Chapter 2: the technical problem to be solved](#chapter-2-the-technical-problem-to-be-solved)
- [Chapter 3: detailed technical solution](#chapter-3-detailed-technical-solution)
- [Chapter 4: advantages over the prior art](#chapter-4-advantages-over-the-prior-art)
- [Chapter 5: key technical points and points to protect](#chapter-5-key-technical-points-and-points-to-protect)
- [Chapter 6: other](#chapter-6-other)
- [De-identification checklist](#de-identification-checklist)
- [What must never enter the delivered body](#what-must-never-enter-the-delivered-body)
- [Formula and parameter consistency checks](#formula-and-parameter-consistency-checks)

This document is a reference for the disclosure's format and chapter content. It is
de-identified and applies across technical fields. Referenced by `disclosure_builder.md`.

---

## Document header

```markdown
# Technical Disclosure Document

**Case name**: [To be filled] A method and system for XXX

**Technical contact**:
- Name: [To be filled]
- Phone: [To be filled]
- Email: [To be filled]

**Patent type**: Invention

---

## Notes

(1) The disclosure must be understandable to the patent attorney; the background art and the detailed technical solution in particular must be written comprehensively, clearly, and completely;
(2) The degree of technical disclosure is measured by whether a person of ordinary skill in the art could implement it without creative effort.
(3) When communicating with the attorney, answer and carefully explain the technical questions the attorney asks, and supplement the corresponding technical material correctly and promptly as requested.
```

When saving into the user's output directory, the **`.md` / `.docx` main filename** must be
**`{normalized case name}_{YYYYMMDDHHmmss}`** (placeholder removal, illegal characters,
truncation, and the timestamp rule are in `disclosure_builder.md` **§7.3**; **every delivery
carries a timestamp**). Avoid a fixed name unrelated to the title.

---

## Chapter 1: technical background and prior art

Heading in the deliverable: `1. Technical background: the closest prior art and its shortcomings`

### 1.1 Prior art

- Search channels, link formats, and prohibitions are governed by Step 5
  **`prior_art_search.md`** (not repeated here).
- **Search description** (put it at the start of 1.1): name the **public databases** and the **search
  terms**. **Do not** write script names such as `cnipa_epub_search.py` or process wording
  such as "search fallback" (see **"How to write the 1.1 search description"** in `prior_art_search.md`).
- List entries grouped by **technical direction** (single-label methods, multi-label
  methods, clustering strategies, and so on).
- Each prior-art entry needs: patent number / document identifier, applicant (or source
  institution), technical solution, application scenario, **limitations**, and a
  **public source URL (required)**.
  - **CNIPA `abstract`**: when the Step 5 JSON carries an **`abstract`**, that entry's
    "technical solution" narrative must be written **only after fully understanding the
    abstract** (see **`prior_art_search.md`**). Never paste long stretches of the official
    abstract into the disclosure body.
  - **URL requirement**: as in `prior_art_search.md` — **at least one** publicly reachable
    link per entry, **verified before writing** as live and matching the bibliographic data.
    **Never invent a link.**
  - **Presentation suggestion**: under each direction, give a dedicated line
    "**Source link**: …", or add a "Link" column to the table.
- Close with a search summary and the **essential differences between this invention and
  the prior art**.

### 1.2 Shortcomings of the prior art

- List them point by point, echoing the limitations in 1.1.
- Foreground the **core deficiency**: the problem the prior art cannot solve.

---

## Chapter 2: the technical problem to be solved

Heading in the deliverable: `2. The technical problem the invention solves`

- Match the shortcomings from chapter one and explain the invention's approach for each.
- Keep it concise; it sets up the detailed solution in chapter three.

---

## Chapter 3: detailed technical solution

Heading in the deliverable: `3. Detailed description of the technical solution`

### 3.1 Background

- A generic description of the application scenario (de-identified: class A/B/C, scenario X).
- An overview of the problem addressed and the core innovation.
- If a manual step is involved, state its precondition (for example, samples must have
  distinguishable salient features).

### 3.2 System block diagram

- Use **fenced mermaid** (`flowchart TB` / `LR` plus `subgraph` layering is recommended);
  keep module names abstract and generic, avoiding business-specific terms.
- Before final delivery, convert to PNG with **`scripts/disclosure/mermaid_render.py`**,
  which also generates Word **by default**. **No** ASCII text diagram is needed — in Word
  the image is authoritative.
- Keep the layout clearly layered; split into several mermaid diagrams when it gets complex.

**mermaid block-diagram template** (replace the title, module names, and edges; the same
`` ```mermaid `` fence as in 3.4):

```mermaid
flowchart TB
  %% [System name] — can be labelled with a Markdown subheading in the body
  subgraph top[" "]
    direction LR
    A["[Module A]"]
    B["[Module B]"]
    C["[Module C]"]
  end
  subgraph mid[" "]
    direction LR
    A1["[Submodule A1]"]
    B1["[Submodule B1]"]
    C1["[Submodule C1]"]
  end
  D["[Module D]"]
  E["[Module E]"]
  A --> B --> C
  A --> A1
  B --> B1
  C --> C1
  A1 --> D
  B1 --> D
  C1 --> D
  D --> E
```

### 3.3 Module functions

**Focus**: each module's **role** and the **relations between modules**. A patent does not
emphasize inputs and outputs.

- Role: what the module does within the overall solution.
- Relations: upstream and downstream dependencies, data and control flow, feedback loops.

### 3.4 System flow

#### Flowchart

- Use a **fenced mermaid** block; **never** an ASCII text-and-arrow flowchart.
- Before final delivery, convert to PNG with the repository's
  **`scripts/disclosure/mermaid_render.py`** (local `mmdc`), which also generates Word
  **by default**. On failure, convert manually with **`md_to_docx.py`** as the terminal instructs.

#### Flow description

- Describe the steps briefly in prose, or map them onto the diagram's nodes. This **does not
  replace** the diagram.
- When the flow involves algorithms, scoring, constraints, or formal variables, put the
  symbol definitions and main formulas together in **3.4.1**, following
  **`disclosure_builder.md` §7.7**.

### 3.4.1 Symbols and formulas

**Writing order**: **symbol and variable definitions** → **core formulas** (including
equation (1)) → prose explanation and the link back to the flow.

#### Symbol table example (usable directly in the body)

```markdown
#### (1) Task-side symbols

| Symbol | Meaning | Subscript/dimension |
|------|------|-----------|
| \(i\) | Task index | \(i=1,\ldots,N\) |
| \(b_{i,\mathrm{cpu}}\) | CPU demand weight of task \(i\) | Dimensionless, \(b_{i,\mathrm{cpu}}>0\) |
| \(b_{i,\mathrm{mem}}\) | Memory demand weight of task \(i\) | Same as above |

#### (2) Node-side symbols

| Symbol | Meaning | Subscript/dimension |
|------|------|-----------|
| \(j\) | Compute node index | \(j=1,\ldots,M\) |
| \(a_{j,\mathrm{cpu}}\) | CPU resource saturation of node \(j\) | Dimensionless; \(a_{j,\mathrm{cpu}}\le 0\) means headroom remains |
```

#### Formula do's and don'ts (mandatory conventions)

| Case | ✅ Recommended | ❌ Avoid |
|------|---------|---------|
| CPU-dimension weight | \(b_{i,\mathrm{cpu}}\) | \(b_i^{cpu}\) (a superscript reads as an exponent) |
| Node saturation | \(a_{j,\mathrm{cpu}} \le 0\) | \(a_j^{cpu} \le 0\) |
| Several dimensions side by side | \(b_{i,\mathrm{cpu}},\, b_{i,\mathrm{mem}}\) | \(b_i^{cpu}, b_i^{mem}\) |
| Display main formula | `\[ M_{ij} = \alpha b_{i,\mathrm{cpu}} + \beta a_{j,\mathrm{cpu}} \tag{1} \]` on one line | Stacking multiple `\\`-broken lines inside the block (renders unreliably) |
| Logical connectives | Write "and \(a_{j,\mathrm{mem}}\le 0\)" outside the formula | `\text{and}` inside the formula |

**Inline vs display delimiters**: choose `\(...\)` / `\[...\]` **or** `$...$` / `$$...$$`
for the whole document, consistent with **`disclosure_builder.md` §7.7**.

### 3.5 Key technical parameters

- Confidence and threshold values: meaning and range.
- Algorithm parameters: formulas and constraints.
- The parameter table must have a **"Symbol" column** that is **character-for-character
  identical to the 3.4.1 symbol table** (do not switch to `^{cpu}` in 3.5 when the body uses
  subscripts).
- Keep it consistent with the body's formulas and the embodiment values.

---

## Chapter 4: advantages over the prior art

Heading in the deliverable: `4. Advantages over the prior art`

- Give the summary argument first, then the detailed points.
- Echo the problems solved in chapter two and the protection points in chapter five.
- Technical detail lives in chapter three; this chapter is mainly argument.

---

## Chapter 5: key technical points and points to protect

Heading in the deliverable: `5. Key technical points and points to protect`

- List the core innovations, each defined concisely.
- Refer to chapter three for the detailed solution ("see 3.4.1 for the specific implementation").
- Avoid repeating long stretches of chapter three's technical detail.

---

## Chapter 6: other

Heading in the deliverable: `6. Other (embodiments, technical effects, example parameters)`

### Embodiments

- Application scenario (de-identified).
- Known classes and unlabelled data scale (de-identified).
- A brief description of the system flow.
- **Technical effect**: quantitative or qualitative.
- **Example parameter settings**: annotate them as "not a limitation on the claims".

---

## De-identification checklist

| Check | How to de-identify |
|--------|----------|
| Business or industry name | Abstract to a generic description |
| Specific class labels | class A, class B, class C, and so on |
| Specific values | "a certain scale", "a preset value", and similar |
| Company or product name | Delete, or write "a certain system" |

---

## What must never enter the delivered body

- **Never** add a **meta footer** anywhere in the document — least of all at the **end** —
  naming the skill repository, an example repository, `patent-disclosure-skill`, an
  `examples/` path, or text such as "teaching/fictional example" or "constitutes no legal or
  technical commitment". The deliverable is a formal technical disclosure and **ends with its
  substantive chapters**.

## Formula and parameter consistency checks

- Formula expression is uniform throughout (confidence weight, density adjustment coefficient, …).
- **Symbol conventions**: resource dimensions use subscripts such as `_{\mathrm{cpu}}`, with
  **no** `^{cpu}` or `^{mem}` superscript-dimension forms.
- **Symbol table complete**: 3.4.1 defines the symbols; every symbol in equation (1) and after
  appears in the table; **no** letter carries two meanings.
- **Formula correctness and logic**: no slips in any equation; inequality directions match the
  prose; formulas and the 3.4 flow / 3.3 modules are mutually derivable; boundary cases do not
  contradict.
- **Cross-section identity**: 3.4.1, the 3.5 "Symbol" column, the chapter six embodiments, and
  the body's formulas are **character-for-character consistent**.
- Threshold ranges consistent (0.5–1.5, 0.8–1.2).
- Parameter naming uniform (no synonymous-but-differently-named variants).
- LaTeX delimiters uniform throughout (`\(...\)`/`\[...\]` or `$`/`$$`, one pair chosen).
- Embodiment values correspond to section 3.5.
