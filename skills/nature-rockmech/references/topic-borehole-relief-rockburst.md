# Topic baseline · Borehole pressure relief and rockburst

## Contents

- [0 · First, avoid a semantic trap](#0--first-avoid-a-semantic-trap)
- [1. Evidence chain for pressure-relief papers (four parts)](#1-evidence-chain-for-pressure-relief-papers-four-parts)
- [1a. Measured reference from five Nature Portfolio pressure-relief/rockburst samples (N05–N09)](#1a-measured-reference-from-five-nature-portfolio-pressure-reliefrockburst-samples-n05n09)
- [2. Evidence chain for rockburst/coal-bump papers](#2-evidence-chain-for-rockburstcoal-bump-papers)
- [3. The four most common overreaches in this topic](#3-the-four-most-common-overreaches-in-this-topic)
- [4. Terms and symbols (topic-specific)](#4-terms-and-symbols-topic-specific)
- [5. Structure templates](#5-structure-templates)
- [6. Pre-submission self-check](#6-pre-submission-self-check)

> Role: the `paper_type` fragments cover "how to write experimental/numerical papers"; this file covers "**what the papers on these two topics should use as evidence, and how far their conclusions can go**".
> Why it is a separate file: pressure-relief and rockburst papers have fixed evidence-chain requirements, and putting them into paper_type would contaminate other subfields (so that "every paper reads like a pressure-relief paper").
> Evidence IDs resolve in `references/evidence-matrix.md`. `[Inferred]` = no sample support.

---

## 0 · First, avoid a semantic trap

**`pressure relief` has two completely different meanings in the rock mechanics literature:**

| Meaning | Typical context | Sample |
|---|---|---|
| Stress relief (the topic of this document) | Borehole pressure relief, roof presplitting, pressure-relief mining | E23, E24 |
| Drainage relief (seepage) | Tunnel drainage holes reduce the external water pressure on the lining | **E26 (TUST 2023)** |

The title of E26 is `Analytical study on the seepage field of different drainage and pressure relief options for tunnels in high water-rich areas` — the pressure relief here means drainage relief and has nothing to do with stress relief. **Its argument structure (threefold validation of the analytical solution) cannot be transplanted to explain pressure-relief boreholes.**

When a manuscript involves both, they must be defined separately, for example `stress relief (mechanical)` and `drainage relief (hydraulic)`.

---

## 1. Evidence chain for pressure-relief papers (four parts)

The most complete measured structure is E23, four parts in progression:

```
1. Evaluation indices of pressure-relief effectiveness (first define "what counts as effective pressure relief")
2. Laboratory verification (similar material / hole-containing specimens, variables isolated)
3. Parameter optimization (number of holes, hole diameter, spacing, arrangement)
4. Field application and effects (control section, monitoring indices, time window)
```

### Part 1 · Indices first, then effects

E23 gives three mutually independent indices:

- **energy dissipation index**
- **strength reduction index**
- **local fracture initiation and propagation degree**

Writing requirements: for each index give the formula + the meaning of its parameters + the data needed to compute it. The three indices are used together so that a single index cannot be challenged as "conveniently chosen to support the conclusion".

`[Inferred]` If only one index is used, the Methods section must explain why that index is sufficient to represent the pressure-relief effect.

### Part 2 · Laboratory verification must isolate variables

E23's approach is worth copying:

- Use a coal-like similar material (W/C = 0.4) rather than real coal, and state the reasons (repeatability, controllable defects)
- Two cases: `Case 1 - Different numbers of drilling holes`, `Case 2 - Same number of holes but different arrangements`
- **Number of holes** and **arrangement** are discussed in two separate sections, not mixed into one

Direct implication: in manuscripts on pressure-relief parameter optimization, variables must be isolated one at a time. If hole diameter and spacing are changed together and the "best effect" is then reported, reviewers cannot tell which parameter is responsible.

### Part 3 · Parameter optimization must give actionable ranges

The field test in E24 gives four groups of design parameters, which is the form engineering journals recognize most readily:

| Parameter | How E24 handles it |
|---|---|
| Presplitting angle and height | Separate subsection `3.2.1 Roof presplitting angle and height` |
| Blasting charge and hole distance | Separate subsection `3.2.2 Blasting charge and hole distance` |
| Temporary support | Separate subsection `3.2.3 Temporary support` |

For each parameter give the value, the basis for choosing it, and the field constraints (equipment capability, geological conditions).

### Part 4 · Field effects need a control

Three acceptable control designs:
- Treated section vs untreated section (different sections of the same roadway)
- Before treatment vs after treatment (time series of the same section)
- Trial roadway vs adjacent roadway

E24 monitors three locations at once: `retained roadway`, `trial roadway`, `active working face` — a three-point comparison, much stronger than a single-point before/after comparison.

The monitoring indices and the time window must be given: what is monitored (displacement, microseismic event rate, energy), for how long, and the sampling frequency.

---

## 1a. Measured reference from five Nature Portfolio pressure-relief/rockburst samples (N05–N09)

All five are in *Scientific Reports*, and all are in your field. They do not follow the flagship-tier conventions (see `evidence-matrix.md` 6.3); their writing is essentially the same in structure as IJRMMS, so they can be used directly as references for **comparable manuscripts**.

| ID | Topic | Figs | Tables | Evidence mix | Abstract structure |
|---|---|---|---|---|---|
| N05 | Burst-prevention mechanism and integrated prevention and control of pressure relief roadways (longwall working face) | **22** | 4 | Theory + numerical + field application | `As a novel method… has been proposed` → engineering background → `Firstly… Then…` → results stacked as **five percentages** |
| N06 | Pressure-relief response and limits of triple boreholes under mining-induced loading | **16** | 6 | Theory + tests + PFC3D + FLAC3D | **One sentence per body of evidence**, four parts in parallel |
| N07 | Parametric study of the layout of parallel long-distance large-diameter boreholes (LDBP) | 12 | 1 | Theory + numerical | `To address the challenge of coordinating…, this study proposes…` → mechanism → parameters → field identification criterion |
| N08 | Static and dynamic load characteristics under the influence of faults and the mechanism of rockburst induction | 12 | 1 | **Purely numerical** (FLAC3D dynamic module, whole process: fault formation → mining-induced slip → dynamic response of the stope) | `The fault slip type rockburst has the characteristics of…` → engineering background → `Research shows that:` → quantified mechanism |
| N09 | Energy-driven failure mechanism of surrounding rock in mining-affected roadways and classified control | **24** | 3 | FLAC3D + field verification (two mines) | `The energy evolution … has a crucial impact` → energy distribution → dual-criterion classification → technology matched to each class → field verification |

### Five points you can copy directly

**1. N06's abstract structure — the best model for a mixed-type paper**

```
Theoretical results show … (dilation and plastic zone, decay of pressure-relief capacity)
Laboratory tests reveal a 30.9% increase in peak strength when loading rates
  rise from 0.1 to 1.5 mm/min …
PFC simulations demonstrate tensile-dominated crack development …
FLAC3D simulations further confirm reduced plastic zone extent …
This work provides theoretical and engineering foundations for …
```

One sentence per body of evidence, one quantified conclusion in each sentence, and the last sentence lands on a design basis. This is easier to use than the M1/M2/M3 classification in `mixed.md` — **the classification is for you to make judgments with, and this skeleton is for writing the abstract**; the two do not conflict.

**2. N05's abstract density — the engineering-journal/SciRep tier allows stacked percentages**

`daily energy release is reduced by 80.8%`, `large energy events are reduced by 90%`, `stopping wall deformation reduced by 25%`, `roof subsidence by 90.3%`, `floor heave by 77.9%`, `remaining 75% area is no impact danger area`.

Six numbers are packed into the last third of the abstract. **The flagship tier cannot be written this way** (the N01–N03 abstracts each have only one headline number), but for an engineering journal or SciRep, writing this way actually makes the evidence look solid.

**3. N07's landing point — a parametric study should give a "criterion identifiable in the field"**

Not a vague "optimized parameters are given", but: `The optimal location for LDBP is the interface between the plastic and elastic zones, which in practice in situ can be identified reliably using the drilling-cuttings method`.

One geometric location + one field identification method (the drilling-cuttings method). **We recommend adopting this as the standard way of writing it**: an optimization conclusion must be paired with an index that can be measured or judged in the field.

**4. N08's route — how to write the abstract of a purely numerical paper so that it reads as evidence-backed**

`put forward the "fault formation - mining induced fault slip - dynamic response of stope" whole process numerical simulation method`, then `Research shows that:` opens three quantified conclusions (stress concentration factor 1.33, affected range of about 140 m, exponential growth of the seismic moment M0).

Takeaway: **a purely numerical paper can stand without reporting tests, provided it gives a staged method name + three quantified results**. Writing "this paper simulates mine X with FLAC3D" does not hold up.

**5. N09's landing point — criterion + classification + technology matched to each class, in three parts**

`K ≥ 1 and V ≥ 1 → impact instability`; `V < 1 → large deformation failure`, then one set of control technology for each class (`Multi-Level pressure yielding` / `Relief-Support`), and finally field verification at two mines.

This is more specific than the statement in Section 2 of this document that "prevention must land on actionable principles": **classification criteria → one technology per class → multi-mine verification**.

### Three links to other parts of this document

- N05–N09 all have **0 Extended Data figures and 12–24 main figures**, consistent with IJRMMS figure and table habits → when targeting SciRep, do not cut figures as for the flagship tier
- N05 uses `novel` 4 times and N07 once → **the SciRep tier allows `novel`**; the three flagship papers use it 0 times
- N06 uses `limitation` 4 times, close to engineering-journal practice → keeping a Limitations paragraph is safe when targeting SciRep, and there is no need to delete it
- N08 and N09 report neither mesh independence nor damping → see the note of the same name in `numerical.md`

---

## 2. Evidence chain for rockburst/coal-bump papers

### Step 1 · Classify first

E19 (a review) divides rockburst into several classes; `strainburst` (strain-type) appears 65 times, with `fault-slip rockburst` alongside it. **The opening must state which class this paper discusses**, or the conclusions cannot be attributed.

Measured: E30 explicitly studies the coupled compression–prying type in `steeply inclined and extremely thick coal seams (SIETCS)`; E36 explicitly studies the strain type under `true-triaxial unloading` conditions.

### Step 2 · Give criteria/indices with formulas and grades

| Sample | Index | Requirement |
|---|---|---|
| E27 | Peak-strength strain energy storage index | Give the formula, give the grading thresholds, and explain the relationship to existing indices |
| E28 | Energy storage and release potential (ESE/DSE/ISE, etc.) | Give linear relations + CoV |
| E19 | Energy indices such as LERR | Give the definitions and discuss their limitations |

Rule: **an index must be computable**. Giving a name without a formula is the most common reason for rejection on this topic.

### Step 3 · Precursors need parameters, thresholds, and hit performance

Three ways of writing up microseismic and AE precursors:

| Format | Parameters | Sample |
|---|---|---|
| Multi-parameter statistical description | Seven parameters: event count MN, energy ME, apparent volume MV, event rate MNR, energy rate MER, apparent-volume rate MVR, development days DD | E32 (with a Mean/Std/Min/Max table) |
| Three precursory quantities + numerical comparison | Apparent stress, apparent volume, dominant frequency; prediction in three stages: foreshock/mainshock/aftershock | E21 |
| Spatiotemporal evolution pattern | Spatial migration and temporal acceleration of microseismic events and AE | E29 |

Requirements:
- For each warning parameter give the **threshold** and the **threshold-setting method** (statistical quantile, historical event back-tracing, machine-learning classification)
- Give the **hit rate and false-alarm rate** (E32 uses a classifier, so performance metrics must be reported)
- Distinguish the criteria for the three stages **foreshock / mainshock / aftershock** (E21's approach)

### Step 4 · Prevention must land on actionable principles

E30's landing point is `principles for its prevention` — prevention principles, not "we recommend strengthening the support".

Examples of acceptable landing points (generalized from the samples):
- Choice of pressure-relief method (drilling / presplitting / blasting) and its conditions of applicability
- Parameter ranges (hole diameter, spacing, angle, height, blasting charge)
- Support type and yielding allowance (E33's bolt-grouting reinforcement gives a theoretical formula for the interface strength increase + a field comparison)
- Warning thresholds and response procedures

---

## 3. The four most common overreaches in this topic

| Overreach | Symptom | Fix | Basis |
|---|---|---|---|
| **Similar material → real coal** | Stating "the pressure-relief effect of the coal mass" directly from conclusions drawn with similar material at W/C=0.4 | State the correspondence and the deviation between the similar material and raw coal | E23 explicitly states the similar-material mix ratio and the reasons |
| **Laboratory scale → field** | Conclusions from Φ50 hole-containing specimens → field hole-diameter design | A field test or a numerical scale transition must lie in between | E24 is a field test, E25 is a numerical size effect |
| **Criterion → prediction** | Proposing an energy storage index and immediately saying it "can be used for rockburst prediction" | Prediction requires the hit rate/false-alarm rate and thresholds | E32 uses a classifier and reports performance; E21 gives three-stage criteria |
| **Single index → conclusion** | Asserting that pressure relief is effective on the basis of a single index | At least two independent indices, or an argument that the single index is sufficient | E23 uses three indices |

---

## 4. Terms and symbols (topic-specific)

| Item | Recommendation | Caution |
|---|---|---|
| rockburst / rock burst | Choose one for the whole paper | After 2021, IJRMMS/RMRE lean toward `rockburst`; TUST and 2010s literature lean toward `rock burst` |
| strainburst | A classification term, not shorthand for rockburst | E19 uses it 65 times; it must be used alongside fault-slip |
| pressure relief | Must be restricted to mechanical | Distinguish it from drainage relief (the E26 trap) |
| destressing | Synonymous with pressure relief; choose one | Do not mix it with de-stress |
| Pressure relief boreholes | `pressure relief borehole` / `large-diameter borehole` | E23 uses drilling; the hole diameter must be given as a number |
| σcd | Reversal point of volumetric strain | The core criterion of pressure-relief effectiveness; the volumetric strain must be given |
| Energy indices | ESE / DSE / ISE / LERR | Give the full name at first occurrence; E28 has a complete symbol table to refer to |

---

## 5. Structure templates

### Pressure-relief papers (paper_type: experimental or numerical)

```
1. Introduction (engineering background: rockburst hazard → pressure relief is the mainstream measure → current parameter selection relies on experience)
2. Evaluation indices of pressure-relief effectiveness (formulas + basis)
3. Laboratory tests / numerical model (similar material or hole-containing specimens; variables isolated)
4. Parameter effects (number of holes → arrangement → hole diameter → spacing, one by one)
5. Field application (design parameters + monitoring with controls at three locations + time window)
6. Discussion (comparison with existing studies; conditions of applicability)
7. Conclusions (actionable parameter ranges + boundaries)
```

### Rockburst papers (paper_type: experimental or mixed)

```
1. Introduction (hazard background → class attribution → gaps in criteria/precursors)
2. Test or monitoring methods (true-triaxial unloading / microseismic system / AE system, with all parameters given)
3. Mechanical and energy response (including volumetric strain and characteristic points)
4. Criteria or indices (formulas + grades)
5. Precursors and early warning (parameters + thresholds + hit rate)
6. Prevention principles (actionable)
7. Limitations (scale, dimensionality, data)
```

---

## 6. Pre-submission self-check

1. Is it clear that `pressure relief` means stress relief rather than drainage relief?
2. Is the rockburst spelling consistent throughout? Is strainburst used only in a classification context?
3. Does the pressure-relief effect rest on ≥2 independent indices? Does each index come with a formula?
4. Are the variables of the laboratory tests isolated one by one (number of holes, arrangement, hole diameter, spacing kept separate)?
5. Is the deviation between the similar material and raw coal stated?
6. Does the field part have a control design (treated/untreated, before/after, trial/adjacent)?
7. Are the monitoring indices, time window, and sampling frequency all given?
8. Does each criterion come with a formula, thresholds, and grades?
9. Do the warning parameters come with a threshold-setting method and a hit rate/false-alarm rate?
10. Do the prevention conclusions give actionable parameters or principles, rather than "strengthen the support"?
11. Is the extrapolation boundary of the conclusions consistent with the Limitations?
