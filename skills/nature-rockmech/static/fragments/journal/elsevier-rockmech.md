# journal: elsevier-rockmech (common stance for Elsevier / Springer rock-mechanics engineering journals)

> Applies to: IJRMMS, RMRE, TUST, IJMST, JRMGE and other engineering journals (common stance layer). For journal-specific differences see `ijrmms.md` and `rmre.md`.
> **This skill is not for Nature-family submissions.** When you need Nature-tier details, read `references/nature-tier-contrast.md` (not loaded by default).
> Evidence IDs resolve in `references/evidence-matrix.md`. `[Inferred]` = no sample support; `[Sample pending]` = sample gap.

---

## 1. Stance summary table (measured in engineering journals, 35 papers)

| Dimension | Engineering journals, measured (E01–E36) | Don't write it like this |
|---|---|---|
| Abstract opening | Engineering or scientific problem first; the first sentence is often a hazard statement | Opening with "we reveal for the first time" |
| First person | `we/our` **0.0–0.9 per 1,000 words**; `here we` **0/35 papers** | `Here we show that…` |
| novelty phrasing | `a new … is proposed` / `is proposed for estimating` | `for the first time we reveal` |
| First-claim phrasing | **0 occurrences** (all zero in the 35 engineering-journal papers + 10 Nature-family papers) | Any "first" claim |
| Main figures / tables | **11–25 figures, 0–7 tables**, no concept of Extended Data | Cutting to 6 main figures + Extended Data |
| Limitations handling | **A separate Limitations subsection** (E10 4.4, E15 5.4, E32 6, E26 numbered) | Tucking a single `may` into the concluding sentence |
| Discussion landing point | **Must land on support / pressure-relief / early-warning / design parameters** | Landing on "a change in the field's understanding" |
| significance framing | **Must be cut** | "of great significance", "important theoretical value" |

Every item in the "Don't write it like this" column is backed by counts: `for the first time` appears 0 times in 45 papers, `here we` appears 0 times in the 35 engineering-journal papers, and Extended Data does not exist in the engineering-journal system. **These three items are the only traces of the 10 Nature-family samples that remain in this fragment — they are here to forbid, not to imitate.**

---

## 2. Abstract opening: engineering problem first (hard evidence)

The first sentences of the 35 measured abstracts fall into three types:

### Type 1 · Problem/hazard first (engineering-journal mainstream)

- E04: `Porosity significantly affects the dynamic response of water-saturated coal and the safety of coal mine engineering in water-rich areas.`
- E23: `Rock bursts are an extreme behaviour in coal mine strata that can cause fatalities and severe economic losses.`
- E24: `Roadway failure control in modern longwall mining has been universally difficult and needs to be resolved.`
- E29: `Rock burst is one of the main coal and rock dynamic disasters in steeply inclined and extremely thick coal seams.`
- E30: `Rock bursts frequently occur in steeply inclined and extremely thick coal seams, posing severe challenges to safe mining.`
- E11: `Understanding the shear behaviour of the interface between rock and cemented paste backfill is critical for the cost-effective geotechnical design of underground CPB structures.`

Structure: `a statement that the phenomenon/hazard exists` → `therefore what this paper does`. The first sentence contains no "we" and no "first".

### Type 2 · Gap first (pivot on However)

- E12: `Numerical simulation is an effective way to study roof strata movement... However, establishing an effective and plausible numerical model is still of great difficulty...`
- E15: `The grain-scale heterogeneity of rock has been found to greatly affect the cracking behaviour in mechanical tests. However, the heterogeneity has been insufficiently considered in hydraulic fracturing.`

Structure: `what exists` → `However + what is missing` → `what this paper adds`. This is the safest opening; both engineering journals and Nature-family journals accept it.

### Type 3 · Method first (usable, but add a landing point)

- E01: `The effects of high strain rates and low confining pressures on the dynamic mechanical properties of sandstone were investigated experimentally with a modified triaxial SHPB system.`
- E05: `To explore the variation in rock acoustic emission characteristics with strain rate, uniaxial compression tests... were conducted...`

Structure: `To explore/To study X, ... were conducted`. **An opening of this kind must add the engineering implication within the next 2 sentences of the abstract**, otherwise it reads as merely "we ran an experiment".

### Openings to avoid (phrasings measured at 0)

| Phrasing | Occurrences across all samples | Verdict |
|---|---|---|
| `for the first time` | **0** | Zero use in the engineering-journal samples; do not use |
| `we reveal` / `we show` / `we demonstrate` | **0** | Zero use; do not use first-person announcement style |
| `first study` / `first attempt` / `first work` | **0** | Zero use |
| `novel` | 27 occurrences / 35 papers (mostly `a novel approach`) | Usable but low frequency; 0–4 per paper is appropriate |

Conclusion: **writing "for the first time we reveal" in an engineering-journal submission announces that you are an outsider.** Use these instead:

- `A new method for X is proposed.`
- `This study proposes X and validates it against Y.`
- `X is investigated experimentally and the implications for Y are discussed.`

---

## 3. How to state novelty correctly

The novelty engineering journals want is not "world first" but "how it is better than existing methods and what it can be used for".

Three-sentence structure:
1. The problem with existing practice (cite 2–3 papers)
2. What this paper does differently
3. How it is better (quantifiable: how much the error drops, how far the range of applicability extends, how many fewer parameters)

Measured: E27 writes `a peak-strength strain energy storage index is proposed for estimating and classifying the rock burst proneness` — a proposal plus a purpose, with no "first". E20 writes `The paper presents a methodology for the calibration of a KCC constitutive model` — a neutral verb.

---

## 4. Acceptance by paper type

Types that engineering journals explicitly accept and Nature-family journals would reject:

| Type | Engineering journals | Measured samples |
|---|---|---|
| Parameter sensitivity study | Accepted | E25 (size effect of hole diameter), E26 (drainage hole arrangement, 4 options) |
| Pure case study / field test | Accepted | E22 (two longwall mines), E24 (field presplitting test), E30, E33 |
| Index proposal and grading | Accepted | E27 (energy storage index), E28 (energy parameters) |
| Methodological improvement | Accepted | E20 (calibration method), E16 (dual-model parameter calibration) |
| Equipment / testing technique | Accepted (short-paper format) | E09 (RMRE Technical Note, 6 pages) |

Implication: **do not package a case study as a "mechanism breakthrough".** E24 is honestly written as `a novel approach of directional roof presplitting (DRP) is introduced and examined through a field experiment` — a field test plus its engineering effect, with no mechanism hype.

---

## 5. Discussion landing point: must give usable engineering implications

The last paragraph of an engineering journal's Discussion must be able to answer "how is this used in the field".

Measured landing wording:
- E33 has a separate subsection `3.4 Engineering advice` — the most direct approach
- E23: three pressure-relief evaluation indices → field application effect
- E24: four design parameters (presplitting angle and height, blasting charge and hole distance, temporary support) → a parameter table that can be applied directly
- E30: `principles for its prevention` — prevention principles
- E28: gives a basis for rockburst prevention and control from an energy perspective

### Landing-sentence template

```
For engineering practice, the results suggest that [parameter] should be
controlled within [range] when [condition]. This is consistent with the
field observations at [project], where [phenomenon] occurred under [condition].
```

Things to avoid:
- Writing only `These findings provide a theoretical basis for...` (empty words: no parameters, no conditions)
- Writing only `The mechanism is revealed.` (engineering journals do not look at the mechanism itself; they look at what the mechanism lets you derive)
- Writing engineering advice as future work (that means it was not done; it is not a conclusion)

---

## 6. significance framing must be cut

Engineering journals dislike "great significance"-style statements. Test: delete the sentence and ask whether any technical information is lost. If none is, it is framing; delete it.

| Delete | Keep |
|---|---|
| `This study is of great significance for the safe mining of coal mines.` | `The proposed index can be used to classify burst proneness before excavation.` |
| `These findings provide new insights into the failure mechanism of rock.` | `The results show that σcd decreases by X% as water content increases from A to B.` |
| `The research has important theoretical and practical value.` | Delete outright, no replacement |

Measured: in the 35 papers the `significan*` word family appears 190 times, but the great majority are statistical/engineering uses such as `significant difference`; **not one paper uses a "great significance for"-style empty phrase as the main concluding sentence**. That is itself evidence.

The closing pattern in engineering journals is **to replace the wording with parameters**, not to replace it with a bounded assertion. Writing `may provide a framework for design` invites the question "so which parameters can it design?"; writing "angle [X]°, height [Y] m, energy reduced by [Z]%" lands.

---

## 7. Measured structural parameters

| Item | Measured range | Notes |
|---|---|---|
| Figures | 11–25 (research papers), 36 (review) | IJRMMS/TUST have many figures; RMRE 4–10 |
| Tables | 0–7 | Tables are used only for calibration tables / test matrices |
| Second-level sections in Results | 3–7 | Fewer than 3 sections means the material has not been broken down |
| Section numbering | Three levels: `1.` / `1.1` / `1.1.1` | Consistent across all samples |
| Abstract | Single paragraph, no subheadings | Consistent across all samples |
| Keywords | 4–6 | — |
| Separate Limitations subsection | Recommended | E10 `4.4`, E15 `5.4`, E32 `6` |

**The engineering-journal system has no Extended Data.** If someone suggests "cut to 6 main figures and turn the rest into Extended Data", that is Nature-flagship practice and does not apply to an engineering-journal submission — see `references/nature-tier-contrast.md`.

---

## 8. Rewrite comparison (same content, two stances)

**Don't write it like this (flagship Nature style; an engineering journal will ask for a rewrite)**

> Rockbursts in steeply inclined coal seams are driven by a coupled compression–prying action that is **not yet understood** at the scale of the roadway. **Here we show**, by combining field monitoring with metre-scale physical models, that the prying path governs the energy release and therefore the burst magnitude. These results indicate how the prying path controls burst initiation, which **may provide** a framework for designing roof pre-splitting in such seams.

**Engineering-journal style**

> Rock bursts in steeply inclined coal seams are induced by the coupled action of compression and prying. Based on this mechanism, the roof is pre-split at an angle of [X]° and a height of [Y] m to interrupt the prying path; field monitoring shows that the burst energy decreased by [Z]% after implementation.

Three differences: the subject changes from "we" to "the phenomenon"; `Here we show` becomes `is induced by`; `may provide a framework` is tightened into a specific angle, height and percentage.

Two accompanying facts: `for the first time` appears 0 times in the 45 samples (35 engineering-journal + 10 Nature-family), so writing it is merely redundant; `Here we` appears 0 times in the 35 engineering-journal papers, so writing it sounds obviously imported.

---

## 9. What this fragment does not cover

This fragment covers **only the engineering-journal stance**. The following has been moved out; when needed, read `references/nature-tier-contrast.md` (not loaded by default):

- The Nature Portfolio four-tier table (Flagship / Nature Communications / Communications series / Scientific Reports)
- Each tier's figure-to-table ratio, `Here we` density, and abstract skeleton
- The conversion moves when resubmitting across the three tiers (cut figures / delete the Limitations section / add Code availability)

**Do not proactively suggest resubmitting to a Nature-family journal or restructuring the manuscript to Nature conventions**, unless the user asks explicitly. When the target is an engineering journal, that advice is harmful.

One item remains an upstream description that no sample in this batch can verify: whether Nature-family journals really reject parameter sensitivity studies.
