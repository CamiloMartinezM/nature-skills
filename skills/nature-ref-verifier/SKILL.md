---
name: nature-ref-verifier
description: >-
  Cross-verify academic references against multiple sources one entry at a time,
  comparing author, title, year, volume, issue, and pages field by field. Flags
  volume-year versus DOI-year conflicts, author-order anomalies, page drift, and
  similar problems, and emits a structured verification report. Handles a whole
  manuscript or proposal reference list in batch as well as single entries, and
  supports pushing corrections back to Zotero.
---

# nature-ref-verifier — Multi-Source Academic Reference Verification

Read `references/common-patterns.md` when handling batch discrepancies, recurring
field errors, DOI/title conflicts, author-order anomalies, page drift, or report
wording. Do not preload that file for other tasks; `manifest.yaml` records the same
on-demand routing, and any new resource must have its load condition written here
as well.

## Trigger phrases

`verify references`, `check references`, `reference verification`, `ref check`

## When to use it

- Final check of a complete reference list before submitting a proposal or manuscript
- Pinpointing the problem when a reviewer reports a citation error
- Bulk-validating references migrated from an older project into a new manuscript
- Periodic health checks on a Zotero library

## Workflow

### Step 1: Parse the input

Three input formats are supported:

**A. A whole manuscript or proposal**
- Extract the full `[N]`-numbered reference list
- Detect each entry's DOI where one is present

**B. A single reference**
- The user pastes one citation string directly
- Or passes a Zotero item key

**C. A BibTeX file**
- Parse the `.bib` directly and verify entry by entry

### Step 2: Query sources in parallel

**Step 2.0 (cheapest, do it first): DOI resolvability check.** For every entry that
has a DOI, request `https://api.crossref.org/works/<DOI>` first: 200 means you should
compare the returned record's title, authors, year, volume, issue, and pages against the
entry with the Step 3 matrix. A record with another title and other authors is a "DOI
pointing at the wrong paper"; a difference in one field of the right paper is an error
in that field. A 404 means only that
Crossref does not hold the DOI, so ask the DOI system itself at
`https://doi.org/api/handles/<DOI>`. If that also answers 404, the DOI does not exist
and is very likely mistyped. If it answers 200, the DOI is registered with another
agency, which `https://api.crossref.org/works/<DOI>/agency` names (`datacite` for arXiv
and Zenodo, for example); verify the entry against that agency or the publisher page.
A single request catches the most common class of error in practice (7 of 9 errors in
one 35-entry audit were of this kind).

For each entry, query the following sources in parallel (availability depends on the
environment configuration):

| Source | Applies to | Typical coverage |
|------|---------|-----------|
| **Crossref** | Non-Chinese journals with a DOI | ~70% (older IEEE entries and Chinese journals are often missing) |
| **IEEE Xplore** | IEEE journals and conferences | Fallback when an IEEE DOI 404s |
| **WebSearch (Bing/Google)** | Entries with no DOI or no indexed source | Last-resort fallback |
| **CNKI / Wanfang** (kimi-datasource / webbridge) | Chinese journals and theses | Required for Chinese-language references |
| **Local Zotero library** (zotero-mcp) | Entries already in the library | Fast comparison against existing data |

**Query strategy:** try the DOI against Crossref first. When the DOI does not resolve,
leads to a different paper, or the entry has none, search Crossref with the whole
reference as written (authors, title, journal, volume, pages, year):
`https://api.crossref.org/works?query.bibliographic=<the reference>&rows=5`. Do not take
the first hit: records of reviews, commentaries and reprints with the same or a similar
title often rank above the paper itself. Accept a hit as the paper only after the Step 3
comparison of title, first author and year, and fall back to a title-plus-author web
search when none of the hits passes.

**Pacing:** without a contact address Crossref serves one request at a time (its
`x-concurrency-limit` response header reads 1; at most five DOI lookups or one search a
second) and answers HTTP 429 beyond that. Send the requests to Crossref one after
another, and repeat a request that got 429 after a pause. "In parallel" here means
across different sources, never several requests at once to one service; subagents that
work side by side share that limit, so each of them paces its requests and repeats after
a 429.

**Batch strategy:** beyond 20 entries, split into groups of 10–15 for parallel
subagents, query each group independently, then merge. At a 35-entry scale, three
parallel subagents complete the work in a single round trip; running serially is an
order of magnitude slower.

### Step 3: Field-level comparison

Run the following comparison matrix over each entry, graded into three severities:

#### 🔴 Critical (must be fixed)

| Check | Description | Typical case |
|--------|------|---------|
| Author **name or order** mismatch | Different first author, reversed order, or fabricated names | Smogavec→Leckebusch, Vainikainen→Mikhnev |
| **Missing authors** | Entry lists fewer authors than the publisher record (common when a 5+ author paper records only the first 3–4). An entry that ends its author list with "et al.", as the Nature style does for long lists, is not missing authors; check that the authors it names are right and in order | TGRS 2019 PCA paper missing 5th author Ge; TAES 2021 UAV paper missing 5th author Kim |
| **Page** difference ≥5 | Compare first page with first page and last page with last page; the larger of the two differences decides. At 5 or more the pages belong to another article or are badly mistyped | Noon: 1309-1319→1444-1449 |
| **Article-number letter misread** | A letter in an article number transcribed as a look-alike digit (T/7, l/1, O/0) | SPIE 101880T recorded as 1018807 |
| **Title keyword** mismatch | Beyond case or punctuation differences | Iwasaki T→Wu K H, Zhang W→Zhu M H |
| **Volume** wrong | The title, authors and pages are those of the record but the volume number differs, outside the Early Access case of the 🟡 table | Entry says volume 530; the record says 529 |
| **Publication year** wrong | The entry's year matches neither the volume year nor the online year of the publisher record (the 🟡 volume-year and Early Access rows cover the cases where it matches one of them) | Entry says 1966; the record says 1965 |
| **DOI does not resolve** | `https://doi.org/api/handles/<DOI>` answers 404, so the DOI is registered nowhere: it is mistyped or invented. A Crossref 404 alone does not show this; DOIs registered with DataCite (arXiv, Zenodo) or CNKI and some older IEEE DOIs are valid but missing from Crossref (see "Known limitations and responses") | 10.1103/PhysRevLett.77.3866→10.1103/PhysRevLett.77.3865 |
| **DOI points at a different paper** | The DOI resolves, but the record it leads to has another title and other authors. A single wrong digit is enough | Abidi 1995: 10.1109/4.482157→10.1109/4.482187; JAG 2017 SVD paper's DOI points at an ERT paper in the same volume; AST 2022 rotor paper's DOI points at a turbine-noise paper |

#### 🟡 Warning (worth confirming)

| Check | Description | Typical case |
|--------|------|---------|
| **Volume year** ≠ DOI year | The volume's year does not match the year encoded in the DOI | Dadrass volume 2025 / online 2024; Ni volume 2022 / DOI contains 2020 |
| **Early Access metadata drift** | When IEEE and similar journals move an Early Access paper to formal publication, volume, issue, pages, and year change; **take the current CrossRef values as authoritative** | TGRS autoencoder paper 59(12):10437-10449,2021 → 60:1-13,2022 |
| **Middle name** missing or extra | "Rabiner L" vs "Rabiner L R" | Usually does not affect retrieval |
| **Issue number** missing | The entry has a volume but no issue, in a citation style that prints issue numbers (IEEE, APA, GB/T 7714). In a style that leaves them out, such as Nature's `Journal volume, pages (year)`, a missing issue is not a finding | Smogavec 2025: 17→17(10) |
| Page difference ≤4 | Minor discrepancy, measured as in the 🔴 page row. An article number is not a page range and must match exactly | Leckebusch 15-24→15-25 |
| Publisher name spelled differently | "IET" vs "IEE" | Historical name change |

#### 🟢 Info (for reference only)

| Check | Description |
|--------|------|
| Different title capitalization | Title Case vs sentence case |
| Abbreviated vs full journal name | "IEEE Trans. AES" vs "IEEE Transactions on Aerospace and Electronic Systems" |
| Punctuation or conjunction differences | "and" vs "&" and similar |

### Step 4: Confidence assessment

Give each entry a single overall confidence grade:

| Grade | Meaning |
|------|------|
| ✅ **Verified** | Sources agree; no change needed |
| ⚠️ **Check suggested** | A 🟡-level discrepancy exists and needs human judgement |
| ❌ **Needs fix** | A 🔴-level discrepancy exists and must be corrected |
| ❓ **Unverifiable** | No source could find it (internal reports, older theses) |

### Step 5: Emit the report

The following output formats are supported:

**Markdown summary report:**
```markdown
## Verification result: 56 references

- ✅ Verified: 42
- ⚠️ Check suggested: 8
- ❌ Needs fix: 4
- ❓ Unverifiable: 2

### ❌ Must be fixed
| # | Problem | Current value | Correct value | Source |
|---|------|--------|--------|------|
| [6] | Wrong author | Smogavec P | Leckebusch J | Wiley |
| [42] | Author order reversed | Vainikainen P… | Mikhnev V A… | IEEE |

### ⚠️ Check suggested
| # | Problem | Detail |
|---|------|------|
| [18] | Volume year / DOI year mismatch | Volume year 2025, DOI year 2024 |

### ✅ Verified
[1]–[5], [7]–[17], [19]–[30], …

### ❓ Unverifiable
| # | What was tried |
|---|------|
| [55] | No DOI; no hit in Crossref or by web search (internal report) |
```

The example is abridged. In a real report every entry number appears in exactly one of
the four groups, so the reader can see what was checked and found right, not only what
was found wrong.

**BibTeX patch:** emit the corrected `.bib` file content directly.

**Zotero update instructions:** emit a list of correction instructions for bulk-fixing
a Zotero library. Note the write-path limitations (measured in 2026):

- **The Zotero 7 local HTTP API (localhost:23119) is read-only** — writes return 501.
  Instability in zotero-mcp-style integrations usually originates in that wrapper layer
  or in Zotero being busy; a direct `curl` probe with `--max-time` is enough to tell.
- **Prefer pyzotero in Web mode for bulk writes** (needs userID + API key; full CRUD,
  with built-in 429 backoff).
- Without a key, the local `/connector/saveItems` endpoint can **add** items, but
  cannot modify existing ones.
- Editing `zotero.sqlite` directly only works with Zotero closed, and requires
  maintaining cross-table relations and version numbers by hand — **last resort only**.
- Before correcting, confirm the item is in the library: if a title search returns
  nothing, the bib came from somewhere else (a reference-management CSV, for example)
  and nothing needs fixing on the Zotero side.

## Multi-source cross-verification strategy

```text
                   ┌─────────────┐
                   │ User input   │
                   │ DOI / title  │
                   └──────┬──────┘
                          │
                          ▼
                   ┌─────────────┐
                   │ Field split  │
                   │ author/title │
                   │ year/vol/pg  │
                   └──────┬──────┘
                          │
           ┌──────────────┼──────────────┐
           ▼              ▼              ▼
    ┌──────────┐   ┌──────────┐   ┌──────────┐
    │ CrossRef │   │  IEEE    │   │ WebSearch│
    │  (DOI)   │   │ Xplore   │   │ (Bing/GG)│
    └────┬─────┘   └────┬─────┘   └────┬─────┘
         │              │              │
         ▼              ▼              ▼
    ┌──────────────────────────────────────┐
    │   Field comparison + severity grade   │
    │  author / title / year / vol / issue │
    │       pages / DOI / journal          │
    └────────────────┬─────────────────────┘
                     │
                     ▼
            ┌────────────────┐
            │   Confidence    │
            │ ✅ ⚠️ ❌ ❓    │
            └────────────────┘
```

## Known limitations and responses

| Limitation | Response |
|------|------|
| **Chinese DOIs are not in Crossref** | Fall back to CNKI / Wanfang (via webbridge or WebSearch) |
| **Older IEEE entries return 404 for their DOI** | Search IEEE Xplore directly (those DOIs are not registered with Crossref) |
| **DataCite DOIs (arXiv, Zenodo, Figshare, Dryad) are not in Crossref** | Read the record at `https://api.datacite.org/dois/<DOI>` and compare title, creators, and year |
| **Theses have no DOI** | Verify title, author, and year via CNKI / Wanfang / ProQuest |
| **Product manuals and patents** | Do not verify metadata; only confirm the source is reachable |
| **Google Scholar cannot find some entries** | Switch search engines (Bing, Baidu Scholar, Semantic Scholar) |

## Environment dependencies

The following tools are optional — enable them when present, degrade when absent:

- `pyzotero[cli]`: the recommended Zotero read/write channel (local read-only plus Web
  read/write; the CLI can be invoked directly by an agent through Bash, with no
  long-running process)
- `zotero-cli` / `zotero-mcp`: Zotero library read/write (local wrapper layer; observed
  to be less stable)
- `kimi-datasource` (scholar): academic search
- `kimi-webbridge`: CNKI queries with an authenticated session
- Baseline WebSearch / FetchURL: general fallback
