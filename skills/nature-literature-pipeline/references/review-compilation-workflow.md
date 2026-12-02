# Manual Review Compilation Workflow

## Contents

- [Stage 1: Inventory what you have](#stage-1-inventory-what-you-have)
- [Stage 2: Fill the gaps](#stage-2-fill-the-gaps)
- [Stage 3: Audience filtering](#stage-3-audience-filtering)
- [Stage 4: Architecture design](#stage-4-architecture-design)
- [Stage 5: Figure planning](#stage-5-figure-planning)
- [Stage 6: BibTeX export](#stage-6-bibtex-export)
- [Appendix: worked example data from a nitrate oxide-film review](#appendix-worked-example-data-from-a-nitrate-oxide-film-review)

The complete review-writing flow from an empty library to submission, for the literature
consolidation stage once the topic direction is settled. It complements the daily automated
pipeline: the pipeline handles ongoing discovery, this file handles concentrated compilation.

## Stage 1: Inventory what you have

### 1.1 Extract from the vault

- Search topic keywords with `gbrain_query` (once in English, once in Chinese).
- Search the broadest keyword with `gbrain_search` (for example `corrosion`) to catch strays.
- Read the core pages closely (a draft review chapter, say) and extract the citation list.

### 1.2 Extract from Zotero

- Search topic keywords with `zotero_search_items`, `qmode=everything`.
- Deduplicate against the vault contents.
- Grade by relevance (A = directly relevant, B = partly relevant, C = background).

### 1.3 Assess the total

- Estimate the reference count and decide whether a supplementary search is needed.
- Compare against the review framework and identify weak subtopics.

## Stage 2: Fill the gaps

### 2.1 Identify the gaps

Common gap types:

- Too little literature on a specific system (the effect of NaNO₂ content, say).
- Sparse data on a specific mechanistic angle (a quantitative spallation criterion, say).
- A systematic gap at a specific timescale (>10000 h) — mark it as a field-level gap rather
  than searching on.
- Missed work from a specific research group.

### 2.2 Targeted search

- Run `web_search` once in English and once in Chinese, covering different keyword combinations.
- Follow the citation chains of key papers (who cited the foundational work in the field?).
- CNKI and Chinese-journal papers from Chinese groups add a lot of information for domestic
  (Chinese) collaborators.

### 2.3 Extract and screen

- Pull full text or abstracts of key papers with `web_extract`.
- Record the gap → literature mapping.
- Re-assess whether the total is sufficient (a target review journal usually expects
  80–150 references).

## Stage 3: Audience filtering

For a version a collaborator will review, apply audience-relevance filtering:

| Principle | Action |
|------|------|
| Areas the reader knows well | Cut what they already know; keep only what is genuinely new |
| Areas the reader is unfamiliar with | Keep the quantitative-data papers in that direction — that is the information gain |
| Too far from the mainline | Cut pure methodology, coating, inhibitor, and carbon-steel papers |
| Low information gain | Cut Chinese-language journal papers (for international collaborators) |
| Keep the reader's own group's work | Keep relevant papers from the same institution (for a given author, keep their institution's series) |

A typical cut ratio: 90 papers down to 50.

## Stage 4: Architecture design

### 4.1 Overall narrative

- One causal chain runs through it: environment chemistry → structure formation → failure
  mode → engineering control.
- Avoid a catalogue-style material A → B → C listing.
- The core chapter (failure modes) takes about 30% of the length.

### 4.2 A typical seven-section structure

```
§1 Introduction               (~8% of words, low citation density)
§2 Chemical environment       (~13%, medium)
§3 Formation/structure/kinetics (~17%, medium-high)
§4 Failure modes ★core         (~27%, high)
§5 Controlling factors        (~13%, medium-high)
§6 Methodology                (~10%, medium)
§7 Engineering implications + outlook (~10%, low)
```

Citation distribution: the core chapter takes roughly 16 of 50 references.

## Stage 5: Figure planning

### 5.1 Type A figures (drawn yourself)

No raw data needed; draw them with the concept-diagrams skill:

- Structure schematics (a two-layer oxide film, say)
- Causal flow diagrams (material chemistry → failure chain)
- Mechanism comparison figures (four failure modes side by side)
- Conceptual phase diagrams (a T–pO²⁻ stability map)
- Methodology comparison tables

Typical count: 8–10.

### 5.2 Type B figures (reproduced)

Taken from published papers, marked "adapted from":

- SEM cross-sections (empirical oxide-film images)
- Quantitative relationship curves (O²⁻ vs. corrosion rate)
- Comparison bar charts (isothermal / thermal cycling / thermal shock)

Prefer landmark papers in the field: the foundational series, representative reviews, and
the most recent breakthroughs.

## Stage 6: BibTeX export

- Create the `.bib` file under `outputs/literature/`.
- Each entry carries title, author, journal, volume, pages, year, doi, and a short abstract note.
- Group entries with `%` comment lines.
- The user drags it into Zotero and tags everything in one pass.

## Appendix: worked example data from a nitrate oxide-film review

Based on a session summary from 2026-06-23. These are that review's concrete parameters,
given for reference:

- Topic: material oxidation and failure in high-temperature environments
- Total references: 90 → 50 (audience-trimmed version)
- Type A figures: 8 (fig1–fig8, see `outputs/figures/`)
- Type B figures needed: 3–4 (SEM cross-section / quantitative curve / Au tracer)
- Length: ~30,000 Chinese characters → ~36–40 typeset pages
- Candidate target journals: *Journal of Chinese Society for Corrosion and Protection*, *Energy Storage Science and Technology*
