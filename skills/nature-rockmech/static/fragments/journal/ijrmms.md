# journal: ijrmms (International Journal of Rock Mechanics and Mining Sciences)

> Elsevier. This batch has **22 research papers** (a further 1 RMRE paper and 1 review are not counted): E01, E04, E05, E07, E08, E10–E15, E17, E18, E20, E21, E23–E25, E27, E28, E35, E36.
> Role: leans toward mechanism and method; accepts specimen scale to field scale; requires a complete evidence chain.
> For the parent-layer stance see `elsevier-rockmech.md`; this file covers only items specific to this journal.

---

## 1. Hard structural items (measured)

| Item | Measured | Notes |
|---|---|---|
| Section numbering | Three levels: `1.` / `1.1` / `1.1.1` | Consistent across all 22 papers |
| Number of top-level sections | **5–7 sections** | 5 is the most common (E01, E05, E07, E10, E11, E17, E24, E36) |
| Length | **9–22 pages**, median 13 pages | Only E15 (22), E17, E13, E12 exceed 20 pages |
| Figures | **11–25 figures**, mean 16 | The only paper near the lower bound is E08 (11) |
| Tables | **0–7 tables**, mean 2.1 | The three papers with many tables: E15 (7, micro-parameter calibration), E27 (6, multiple lithologies), E07 (5, fractal) |
| Keywords | `Keywords:` on the first page, 4–6 | — |
| Declaration sections | `Declaration of competing interest` / `CRediT authorship contribution statement` | E20 has the former, E30 the latter |
| Abstract | Single paragraph, no subheadings | Without exception in all 22 papers |

---

## 2. Four section skeletons (all copied from the H1 chains)

### Skeleton A · Classic five sections (the majority)

```
1. Introduction
2. <methods/apparatus/materials>      (Test system / Experimental setup / Materials and methods / Test methodology)
3. <results>                          (Test results / Experimental results / Results and analysis)
4. Discussion
5. Conclusions
```

Examples: E05 (`1.Introduction / 2.Experimental setup / 3.Results and discussion / 4.Conclusions`, four sections), E07 (`Materials and methods / Experimental results / Discussion / Conclusions`), E10 (`Test methodology / Results and analysis / Discussion / Conclusions`), E14 (`Materials and methodology / Experimental results and interpretations / Discussion / Conclusion`).

### Skeleton B · Results and Discussion merged

```
1. Introduction
2. Methods
3. Results and discussion
4. Conclusions
```

Examples: E01, E05, E11 (`Summary and conclusions`). Whether to merge depends on the amount of evidence: a single-line narrative (one variable, one curve) merges; multiple evidence sets (mechanics + energy + AE) stay separate.

### Skeleton C · Numerical, multi-part

```
1. Introduction
2. Governing equations / Numerical methodology
3. Numerical solutions / implementation
4. <application: specific case>
5. Discussion
6. Conclusions
```

Examples: E12 (`Governing equations / Numerical solutions / Numerical study of the strata movement…/ Conclusion`), E13 (`Summary of phase-field method / Coupling of THM and damage / Numerical implementation / Behavior of COx claystone / THM analysis / Conclusion`), E15 (`Numerical methodology / Typical hydro-mechanical responses / Effect of in-situ stresses / Discussion / Conclusions`).

**Characteristic of numerical papers: the method itself takes 2–3 sections, the application takes 1–2 sections, and a Discussion is mandatory.** This agrees with the seven-step chain in `numerical.md`.

### Skeleton D · Integrated prevention/process papers

```
1. Introduction
2. Evaluation criteria / mechanism identification
3. Laboratory or numerical verification
4. Optimization / parameter analysis
5. Conclusions
```

Examples: E23 (`Evaluation criteria of pressure relief drilling / Laboratory experimental study / FRACOD Validation / Optimization simulation / Conclusions`), E27 (`Brief descriptions of Wet / Single cyclic loading-unloading test / Test results / New criterion / Discussion / Conclusions`).

**This journal accepts this kind of manuscript well, provided the evaluation criteria are established first, then verified, then optimized**; the order cannot be reversed.

---

## 3. Four abstract-opening types (real first sentences)

| Type | Example | Structure |
|---|---|---|
| **Significance/hazard first** | E04: `Porosity significantly affects the dynamic response of water-saturated coal and the safety of coal mine engineering in water-rich areas.`<br>E23: `Rock bursts are an extreme behaviour in coal mine strata that can cause fatalities and severe economic losses.`<br>E24: `Roadway failure control in modern longwall mining has been universally difficult and needs to be resolved.` | One sentence stating the importance or hazard → therefore what this paper does |
| **Aim first** | E05: `To explore the variation in rock acoustic emission (AE) characteristics with strain rate, uniaxial compression tests… were conducted…`<br>E07: `To study the influence of hydraulic slotting inclination on the mechanical behaviors of coal seam…, uniaxial compression experiments… were conducted…`<br>E28: `To estimate the energy storage and release performances of rock pillars…, several series of single-cyclic loading-unloading tests… were conducted` | Opens with `To + verb`; main clause in the passive |
| **Gap first** | E12: `Numerical simulation is an effective way to study roof strata movement… However, establishing an effective and plausible numerical model is still of great difficulty…`<br>E15: `The grain-scale heterogeneity of rock has been found to greatly affect the cracking behaviour in mechanical tests. However, the heterogeneity has been insufficiently considered in hydraulic fracturing.`<br>E18: `Predicting areas of increased propensity for roof deformation is crucial… Current practices rely largely on assessing rock mass strength… in isolation.` | What exists → However/Current practices says what is missing → what this paper adds |
| **Method/result first** | E20: `The paper presents a methodology for the calibration of a Karagozian-Case Concrete (KCC) constitutive model…`<br>E27: `Judgement of rock burst proneness… is one of the basic problems in the field of rock burst research. In this study, a peak-strength strain energy storage index is proposed…` | Neutral verbs (presents / is proposed); no `we` |

None of the four types contains `we` or `for the first time`. **`here we` appears 0 times in the abstracts of this journal's 22 papers.**

---

## 4. Whether Discussion stands as its own section

Count: **10 of the 22 papers have a separate Discussion or Discussions section** (E07, E08, E10, E14, E15, E17, E21, E27, E28, and E04's `Discussion on efficient methods…`), and E24 merges it as `Conclusions and discussion`.

Decision rules:
- **Numerical papers must have it as a separate section** (E12, E13, E15, E17 all do)
- **For experimental papers, it depends on whether there is a cross-literature comparison**: a paper that reports only its own data may merge it; a paper that compares against results from 3 or more other papers must have a separate section
- The content of a separate Discussion is not a restatement of the results but: comparison with the literature → mechanistic attribution → boundaries of applicability

---

## 5. This journal's unwritten requirements (four)

### 1. Mechanism claims need independent evidence

E08 uses three sets: stress–strain + strain energy + **AE hypocenter location**; E07 uses mechanical behavior + AE response + fractal dimension (the algorithm is given in full in 3.3.1–3.3.3). One data set plus a long mechanism narrative will draw a request for additional experiments.

### 2. Indices must come with formulas and grades

E27's energy storage index comes with a formula and grading thresholds; E28 gives linear relations for the energy parameters, with CoV; E23 gives three pressure-relief evaluation indices (energy dissipation index, strength reduction index, local fracture initiation degree). Giving only a name without a formula is the most common reason for being sent back for revision.

### 3. Numerical parts must report model details

E20 gives the four-step KCC calibration (failure surface / EOS / DIF / damage parameters), a characteristic element length of 1.25 mm, and two rigid-wall boundaries; E13 compares two meshes and states `almost insensitive to mesh size`; E12 gives a local damping of 0.1 and the critical-time-step formula.

See `numerical.md`: mesh independence is explicitly addressed in only 2 of the 22 papers (E13, E20); it is a bonus, not the common standard.

### 4. Field parts must give actionable parameters

The field sections of E23 and E24 give the number of holes, hole spacing, angle, height, and charge level. Abstracting this to "achieved good results" will draw a request to supply the numbers.

---

## 6. Recommended figure and table configuration

Default configuration when submitting to IJRMMS (medians taken from the 22-paper ranges):

- **14–18 figures**, **1–3 tables**
- 5–6 first-level sections, 3–7 second-level sections
- 12–16 pages (including references)
- A separate Discussion depends on the type of evidence (see Section 4)
- The abstract uses one of the four types; the first sentence contains no `we`
- The concluding paragraph lands on engineering parameters

---

## 7. Things to avoid

| Avoid | Basis |
|---|---|
| `for the first time` | Zero uses in the 22 papers (also zero in the combined 45 papers: 35 engineering-journal + 10 Nature-family) |
| `here we` / `we show` | Zero uses in the 22 papers |
| An abstract written as an experiment list, "we did A, B and C" | The first sentences of all four types are non-list-style |
| A conclusion that only says "the mechanism is revealed" | This journal requires an engineering landing point |
| Mixing rockburst / rock burst within one paper | E27 is a real counter-example (25:49 coexisting); do not imitate |
| Suggesting cutting figures into Extended Data | This journal's system has no Extended Data; see `references/nature-tier-contrast.md` |
