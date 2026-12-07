# Terminology and symbol baseline · English-language rock mechanics / mining engineering journals

## Contents

- [1. Six must-check distinctions](#1-six-must-check-distinctions)
- [2. Units and dimensions](#2-units-and-dimensions)
- [3. Minimum sufficient set for specimen size and conditions](#3-minimum-sufficient-set-for-specimen-size-and-conditions)
- [4. AE parameters (terminology basis for failure mode 4)](#4-ae-parameters-terminology-basis-for-failure-mode-4)
- [5. Journal-side terminology differences](#5-journal-side-terminology-differences)
- [6. Ledger initialization template](#6-ledger-initialization-template)

> Role: `../../nature-shared/core/terminology-ledger.md` prescribes only the **process** (build the ledger first, lock it, keep it consistent throughout) and gives no **content**. This file supplies the domain defaults.
> Usage: when you first handle a manuscript, use this file to initialize the ledger instead of judging from scratch each time. When the manuscript's actual usage conflicts with this file, **follow the manuscript and record it in the ledger**; this file provides default recommendations only.
> Each conclusion carries an evidence ID, and IDs resolve in `evidence-matrix.md`. `[Inferred]` = a general convention with no sample support.

---

## 1. Six must-check distinctions

### 1. rockburst / rock burst (with count evidence)

Distribution of wording measured in 9 papers (number of occurrences in the full text):

| Evidence | Journal / year | `rockburst` | `rock burst` | Tendency |
|---|---|---|---|---|
| E21 | IJRMMS 2021 | 149 | 0 | One-word form |
| E32 | RMRE 2025 | 181 | 3 | One-word form |
| E28 | IJRMMS 2023 | 74 | 7 | One-word form |
| E19 | JRMGE 2023 (review) | 675 | 30 | One-word form |
| E27 | IJRMMS 2019 | 25 | 49 | **Mixed within the same paper** |
| E23 | IJRMMS 2019 | 3 | 34 | Two-word form |
| E29 | RMRE 2019 | 7 | 202 | Two-word form |
| E30 | TUST 2020 | 20 | 172 | Two-word form |
| E36 | IJRMMS 2010 | 13 | 31 | Two-word form |

Conclusion: **both spellings are in circulation; after 2021, IJRMMS/RMRE clearly lean toward the one-word form `rockburst`, while TUST and 2010s literature lean toward the two-word form `rock burst`.**

Rules:
- Choose only one spelling for the whole paper. This covers figure captions, table headers, and the body text outside reference titles (references keep the original spelling of the title).
- Submitting to IJRMMS / RMRE with references mostly from after 2020 → default to `rockburst`.
- Submitting to TUST or continuing the research group's existing manuscripts → default to `rock burst`.
- **Never mix the two within one paper**: E27 is a real counterexample, with 25:49 coexisting throughout the paper, and reviewers will treat it as a proofreading lapse.
- The hyphenated form `rock-burst` appears only in a few places in E08 and E19; do not use it.

### 2. `strainburst` is a separate term, not shorthand for rockburst

It appears 65 times in E19, 15 times in E36, and 6 times in E21.

- `strainburst` = strain-type rockburst (caused by excavation unloading in high-stress hard rock), listed alongside `fault-slip rockburst` (fault-slip type); it is a **classification term**.
- Do not treat strainburst as a synonym for rockburst to avoid repeating the word.
- Use it only when classification is explicitly being discussed; otherwise use rockburst throughout.

### 3. UCS / peak strength / uniaxial strength

Occurrences of the abbreviation `UCS`: E07 25, E20 22, E18 14, E10 7, E28 6, E17 5, E02 3, E27 3 — the abbreviation itself is in common use.

Rules:
- At first occurrence write the full term + abbreviation: `uniaxial compressive strength (UCS)`; after that use only `UCS`.
- **`UCS` ≠ `peak strength`**: UCS is the peak under uniaxial conditions; `peak strength` is the peak at any confining pressure. E02 and E03 consistently use `peak strength`, not UCS, when discussing triaxial tests.
- `uniaxial strength` is ambiguous wording: if it equals UCS, write "uniaxial strength (i.e., UCS)" at first occurrence; otherwise use UCS instead.
- For table-header format see E10 and E28: `UCS σc (MPa)` — the abbreviation + symbol + unit trio, all three present.

### 4. σc is the most overloaded symbol in this literature (four measured meanings)

| Evidence | Actual meaning of σc |
|---|---|
| E10 | UCS, i.e. uniaxial compressive strength |
| E28 | Peak strength (including triaxial) |
| E13 | Confining stress |
| E30 | Critical stress at rockburst |

Rules:
- **σc must be defined at first occurrence and must never carry two meanings at the same time.**
- Recommended: use σp or σ₁ (at peak) for peak strength, σ_ucs for UCS, and σ₃ or σ_conf for confining pressure.
- If the manuscript insists on σc, only one meaning is permitted throughout, and the other concept must change symbol.

### 5. confining pressure vs lateral pressure

Occurrences of `confining pressure`: E02 79, E01 54, E20 14, E16 9, E13 4. Occurrences of `lateral pressure`: E30 12, E36 1.

Rules:
- Use `confining pressure` by default.
- Keep `lateral pressure` only when it refers to lateral pressure without involving confining-pressure control (E30's usage); otherwise replace it.
- The relationship to σ₃ must be written out clearly: whether it is conventional triaxial with σ₂=σ₃, or true-triaxial with σ₂≠σ₃. E08 and E36 are true-triaxial, so the two must be distinguished.

### 6. Symbols and determination of stress characteristic points

| Concept | Recommended symbol | Definition basis | Evidence |
|---|---|---|---|
| Crack initiation stress | σci | Crack initiation; the volumetric strain begins to deviate from linearity | E07, E10 |
| Crack damage stress | σcd | **Reversal point of volumetric strain / onset of dilation** | Stated explicitly in E03; used in E08, E17 |
| Peak strength | σp or σ₁ᵖ | Maximum of the stress–strain curve | E02, E03, E28 |
| Residual strength | σr | Post-peak stable segment | E03 |
| Volumetric strain | εv = ε1 + 2ε3 | Conventional triaxial | Given explicitly in E02 |

Rules:
- The definition of σcd must be written as the "reversal point of volumetric strain" rather than a vague "onset of damage"; E03's wording can be reused directly.
- When reporting peak strength, state how it was determined (maximum stress / at a specified strain); E28's approach is to give the definition first and then the value.

---

## 2. Units and dimensions

| Quantity | Unit | Do not mix with | Evidence |
|---|---|---|---|
| Stress | MPa | Writing it together with GPa; leaving the unit off inside tables | E02, E10, E28 |
| Elastic modulus | GPa | Writing it together with MPa (must be uniform within one table, or give the unit in the column) | E20, E28 |
| Displacement rate | mm/min or mm/s | **Must not be mixed with strain rate s⁻¹** | E10 gives both `0.3 mm/min (5.0×10⁻⁵ s⁻¹)` |
| Strain rate | s⁻¹ | Using the three forms 1/s, s^-1 and sec⁻¹ interchangeably | E01, E05, E06 |
| Stress rate | MPa/s | Mixing it with mm/min | E02 gives both 0.1 MPa/s and 0.05 mm/min |
| Energy density | MJ/m³ or mJ/mm³ | Mixing it with J (energy vs energy density) | E08 states explicitly that "strain energy actually means energy density" |

**E10 and E02 are the most standard examples: give mm/min for displacement control and, alongside it, the converted s⁻¹ or the stress rate.** Giving only mm/min without the strain rate will draw a request for it in dynamic or rate-dependent studies.

---

## 3. Minimum sufficient set for specimen size and conditions

Measured wording (all taken from the original papers):

- E01: `Φ50 mm × 50 mm`, `L/D = 1:1`
- E02: `Φ50 × 100 mm`, confining pressure 0.1 MPa/s, axial load 0.05 mm/min
- E03: `50 mm in diameter`, `102 mm long`, 0.005 mm/s
- E10: `0.3 mm/min (5.0 × 10⁻⁵ s⁻¹)`
- E28: `Φ50 mm × 100 mm` cylinders and `50 mm × 50 mm × 100 mm` prisms prepared per ISRM, equivalent loading rate 1.0 MPa/s
- E07: preamplifier gain 40 dB, threshold 45 dB, 0.200 mm/min

Rule — every specimen-conditions paragraph must be able to answer the following eight questions; each missing item is an opening for a request for more experiments:

1. Lithology + source location (E02 goes down to "the 240 level of the Baoshan main shaft, Hunan")
2. Diameter × height, with the height-to-diameter ratio
3. End-surface preparation (grinding flat / parallelism / whether friction-reducing shims were used)
4. Control mode (displacement in mm/min or stress in MPa/s) + the specific value
5. Converted strain rate (mandatory for dynamic/rate-dependent studies)
6. Moisture condition (dry / natural / saturated; saturation method and duration)
7. Number of specimens n and exclusion criteria
8. Loading machine model and capacity (E02 gives a maximum confining pressure of 100 MPa and a maximum deviatoric stress of 500 MPa)

Write dimensions in one consistent form: `Φ50 mm × 100 mm` (diameter × height); do not use `50×100 mm`, which omits the diameter symbol.

---

## 4. AE parameters (terminology basis for failure mode 4)

| Parameter | Meaning | Must report | Evidence |
|---|---|---|---|
| hit | A signal that exceeds the threshold | Threshold value in dB, PDT/HDT/HLT | E05, E07 |
| count / ring-down count | Ring-down count | Whether threshold compensation was applied | E05 |
| amplitude | Amplitude in dB | Preamplifier gain | E05, E07, E36 |
| RA | Rise time / amplitude | Calculation window | E05 |
| AF | Average frequency (ring-down count / duration) | Calculation window | E05, E09 |
| b-value | Slope of the amplitude–frequency relation | Number of events used for the calculation and the fitting interval | E19 |
| energy | Absolute energy or relative energy | Calibration method | E36 |

Measured acquisition parameters (usable directly as default recommendations):

- Preamplifier gain **40 dB**: E05, E07 and E36 agree
- Detection threshold **45 dB**: E05 and E07 agree
- Sampling rate: E05 uses 40 Msps (SHPB) and 10 Msps (conventional); E36 uses 1 MHz
- Timing parameters: E05 gives PDT 200 μs / HDT 800 μs / HLT — they must be stated in the Methods
- Number of sensors: E07 uses 8, E05 uses 4 PICO sensors (550 kHz resonant)
- Source location: E08 reports AE hypocenter locations; the location error and the assumed wave velocity must be given

Rule: an RA–AF classification must give the basis for the dividing line (slope value or clustering method); E05 uses k-means clustering, which is a reproducible way of writing it; writing only "low RA and high AF means tensile type" without a basis for the boundary does not pass.

---

## 5. Journal-side terminology differences

| Item | IJRMMS / RMRE | TUST |
|---|---|---|
| Rockburst spelling | rockburst (mainly after 2020) | rock burst is also in common use |
| Section numbering | Numeric 1./1.1 | Numeric 1./1.1 (same) |
| Abstract structure | Single paragraph, no subheadings | Single paragraph, no subheadings |
| Number of keywords | 4–6 | 4–6 |
| Symbol list | Some journals require a nomenclature (E28 has one) | Rare |

`nomenclature` table: E28 provides a complete symbol table (including abbreviations such as CoV, ESE and DSE), and E19 has abbreviations. If the manuscript uses more than 12 symbols, adding a nomenclature is recommended; this is what E28 does.

---

## 6. Ledger initialization template

The first step when you receive a manuscript: fill in the table below completely before touching the text:

| Canonical term | First-use definition | Variants seen in source | Decision |
|---|---|---|---|
| rockburst | — | rock burst / rock-burst | Use rockburst throughout |
| UCS | uniaxial compressive strength | uniaxial strength / σc | Full term + abbreviation at first use; σc does not carry this meaning |
| peak strength | Stress peak at that confining pressure | UCS / strength | Keep separate from UCS |
| σcd | Reversal point of volumetric strain | damage stress / σcd | Keep σcd |
| confining pressure | — | lateral pressure | Use confining pressure |
| AE hit | Signal above the threshold | event | Use hit for signals, event for source localization |

Order of decisions: **lock terms first, then symbols, then units, and only then edit sentences.** Reversing the order causes rework.
