# paper_type: experimental (experimental rock mechanics papers)

> Applies to: manuscripts whose main evidence comes from laboratory tests — uniaxial/triaxial/true-triaxial, cyclic loading–unloading, unloading, coupled static–dynamic loading, hole-containing or flawed specimens, AE and energy evolution, rock–backfill composites.
> Does not apply to: purely numerical papers, purely field-monitoring papers, reviews.
> Evidence IDs resolve in `references/evidence-matrix.md`. `[Inferred]` = a general convention with no sample support.

---

## 1. Ordering of Results

An experimental Results section has only three usable organizing skeletons; choosing the wrong skeleton is more damaging than writing a wrong sentence.

### Skeleton A · Progress along variable gradients

Applies to: controlled tests on one or two variables, where the variable itself is the paper's selling point.

- Each second-level section = one range of levels of a variable + one response conclusion
- Section titles must be written as "variable + response"; never "Results and analysis"

Measured: E06's `4.1 Influence of static axial pre-stress and impact velocity on crack…`, `4.2 Influences of static and dynamic factors on the dynamic indirect…`, `4.3 Degree of fragmentation`; E23's `3.2.1 Case 1 - Different numbers of drilling holes`, `3.2.2 Case 2 - Same number of holes but different arrangements` (first by number of holes, then by arrangement; a two-level progression).

E23's approach is worth copying: it splits "number of holes" and "arrangement" into two Cases instead of mixing them in one section. Reviewers can tell from the structure alone that the variables are cleanly isolated.

### Skeleton B · Parallel chain of observables

Applies to: the same batch of specimens measured for several physical quantities (stress, energy, AE), where the selling point is mutual corroboration by multiple methods.

- One observable per section; within the section, discuss only that quantity's response
- Order from "mechanical quantities → energy quantities → acoustic emission quantities", from the outside in

Measured: E07's `3.1 Mechanical behaviors` → `3.2 AE responses` → `3.3 Fractal characteristics of AEs` (three-level; the third level splits again into 3.3.1–3.3.3 for the algorithm implementation); E08's `3.1 Stress–strain relationships` → `3.2 Strain energy characteristic` → `3.3 AE characteristics and AE hypocenter locations`.

### Skeleton C · Progress along the evidence chain (phenomenon → model → microscale verification)

Applies to: manuscripts that build a predictive model or give a mechanism conclusion. This is the strongest skeleton and also the one most easily written as a running log.

- Phenomenon → quantitative regularity → model → microscale/independent verification
- End each second-level section with a sentence saying "this leads to the question of the next section"

Measured: E03 uses 7 second-level sections: `3.1 Analysis of nuclear magnetic data` → `3.2 Peak strength and peak strain` → `3.3 Post-peak strength` → `3.4 Deformation behaviours` → `3.5 Post-peak strength prediction model` → `3.6 Failure mode` → `3.7 XRD and SEM scanning`. The last two sections are independent verification, not supplementary material.

### Selection rule

| Your experimental design | Skeleton |
|---|---|
| One/two-variable controlled test, no model | A |
| Multiple observables, no model | B |
| Predictive model or mechanism claim | C |

### General hard constraints

- 3–7 second-level sections (measured 3–7: E07 three sections (three-level), E28 two, E03 seven). Fewer than 3 means the material was not split up; more than 7 means it was not merged.
- Each section is allowed only one argument. Two instances of "in addition" in one section mean it should be split.
- Section titles must not contain a merged, empty title such as "Results and discussion" (E04 and E05 use the merged form, which is acceptable but not a model; the section titles of E23 and E24 are of higher quality).

---

## 2. Minimum sufficient set for describing specimens and conditions

All eight questions must be answerable for the description to count as acceptable (same origin as failure mode 1 in `failure-modes-rockmech.md`):

1. lithology + source location (down to the mine / mining level)
2. diameter × height + height-to-diameter ratio
3. end-surface preparation (grinding flat / parallelism / friction-reducing shims)
4. control mode + rate value (displacement in mm/min or stress in MPa/s)
5. equivalent strain rate in s⁻¹ (mandatory for rate-dependent studies)
6. moisture condition, saturation method and duration
7. number of specimens n and exclusion criteria
8. machine model and capacity (load range)

### Writing template (copy the structure, not the numbers)

```
Cylindrical specimens of [lithology] were cored from [source/mining level] with a
diameter of Φ50 mm × 100 mm (height-to-diameter ratio 2:1). Both end
surfaces were ground to a flatness of [X] mm and parallelism of [Y] mm
following the ISRM suggested method. Specimens were oven-dried at
[temperature] °C for [duration] h to reach a moisture content of [X] %.
Tests were conducted on a [machine model] with a maximum axial load of
[X] kN and a maximum confining pressure of [Y] MPa. Confining pressure
was applied at 0.1 MPa/s to the target value; the axial load was then
applied under displacement control at 0.05 mm/min, corresponding to a
strain rate of [X] s⁻¹. Three specimens were tested under each condition;
results differing by more than [X] % from the group mean were discarded.
```

Key points:
- **Give both mm/min and s⁻¹**. E10 writes `0.3 mm/min (5.0×10⁻⁵ s⁻¹)`; E02 writes `0.1 MPa/s` for confining pressure + `0.05 mm/min` for axial load. Giving only mm/min without the conversion will get you asked to add it in rate-dependent studies.
- **Cite the ISRM suggested method for end-surface preparation**; E28 cites the ISRM standard directly for machining both cylinders and prisms.
- **State the machine capacity**; E02 gives explicitly a maximum confining pressure of 100 MPa and a maximum deviatoric stress of 500 MPa.
- For dynamic tests, add: the pulse shaper type (E01 uses a half-sine pulse shaper), bar diameter and wave speed (E06 gives a 50 mm bar, 5667 m/s, elastic modulus 250 GPa), and the strain-rate range (E06 gives 100–10³ s⁻¹).

Write dimensions uniformly as `Φ50 mm × 100 mm`, not `50×100`.

---

## 3. Reporting scatter

n=3 is acceptable, but **do not report only the percentage difference**. Four acceptable formats, ranked by strength of evidence:

| Format | Example | Evidence | Strength |
|---|---|---|---|
| Individual values listed + mean | 0.78 / 0.85 / 1.26 MPa → mean 0.96 MPa | E06 | Strongest; the reader can check the scatter |
| Mean ± standard deviation | standard deviation 17.25% / 12.07% | E28 | Strong |
| Mean + coefficient of variation | CoV max < 1.51% | E28 | Strong (saves the most space) |
| Descriptive-statistics table | Mean / Std / Min / Max, seven parameters | E32 | Strong; suits many parameters |
| Controlled at the test-design level | three specimens measured at the same strain rate (94–105 s⁻¹) to avoid scatter | E04 | Up-front treatment; a bonus |

### Wording to avoid

- When the difference is < the group's standard deviation, do not use "increase / decrease / significant". Use "no systematic difference beyond the within-group scatter" instead.
- Do not use "on average" without giving n.
- The result of a single specimen can only be written as "representative specimen"; it cannot be written as the strength under that condition.

### When to use tables

When there are many conditions (≥3 variables × ≥3 levels), use tables rather than figures to carry the raw data: E32 uses 5 tables to carry the seven-parameter statistics, and E02 uses 6 tables to carry the moisture-content test matrix. For the division of labor between figures and tables see Section 6.

---

## 4. Curves and characteristic points

### Points that must be marked (each missing one is a reviewer comment)

| Point | Symbol | How to define it | Evidence |
|---|---|---|---|
| Crack closure | — | the turning point at which the stress–strain curve changes from concave-up to linear | E02 (marked as point A) |
| Crack initiation stress | σci | newly formed cracks begin stable propagation; the volumetric strain departs from linearity | E07, E10 |
| Crack damage stress | σcd | **reversal point of volumetric strain, onset of dilation** | E03's original wording "reversal point of volumetric strain at the onset of dilation"; used by E08, E17 |
| Peak strength | σp / σ₁ᵖ | the maximum stress on the curve, with how it is determined stated | E02, E03, E28 |
| Residual strength | σr | stress in the stable post-peak stage | E03 |

### Volumetric strain must be reported

Conventional triaxial: `εv = ε1 + 2ε3` (E02 writes the formula out directly and marks the zero-crossing point C of εv).

Why this is a hard requirement: the core evidence in pressure-relief and rockburst studies is the **onset of dilation**, i.e., the reversal point of εv. E03 uses it to define σcd, E08 uses it to switch the loading control mode (once σcd is approached, switching from 0.5 MPa/s to 0.015 mm/min), and E17 uses it as the creep damage threshold. Without volumetric strain, these conclusions have no fulcrum.

### State how peak strength was determined

- Taken as the maximum stress on the curve: say so explicitly
- Taken at a specified strain (e.g., 1% strain): give the strain value
- Post-peak cyclic tests: state how the peak of each cycle is defined (E03 uses `σp(i)` and `σcd(i)` with the cycle index)

### Explain any switch of control mode

When the peak section uses stress control and the post-peak section uses displacement control, the switch point must be stated clearly. E08's wording is "when σ₁ approached σcd, the loading mode was changed to displacement control at 0.015 mm/min". This is the standard treatment for post-peak stability; without it, reviewers will question whether the post-peak data are reliable.

---

## 5. Figure-to-table ratio

### Measured statistics (35 papers, by journal)

| Journal | Papers | Figs (mean / range) | Tables (mean / range) |
|---|---|---|---|
| IJRMMS (non-review) | 24 | ≈16 / 11–25 | ≈2 / 0–7 |
| RMRE | 5 | ≈5 / 1–10 | ≈3 / 0–6 |
| TUST | 3 | ≈17 / 12–25 | ≈1 / 0–2 |

How to read it:
- **IJRMMS experimental papers are figure-dominated**, with 11–25 figures and usually 0–2 tables. The three papers with many tables are exceptions: E15 (7 tables, micro-parameter calibration), E27 (6 tables, energy parameters of six rock types), E07 (5 tables, fractal dimensions).
- **RMRE's main text is tighter**, with 4–10 figures and 0–6 tables. E02 is typical: 4 figures and 6 tables, with the entire test matrix compressed into tables.
- **TUST has many figures and few tables**; field papers carry large numbers of figures (E30: 25 figures, 1 table).

Strategy: for IJRMMS, build out the figures and keep tables to 2 or fewer; for RMRE, move the test matrix into tables and keep only the key curves as figures.

### Choosing figure types

| Situation | Use | Don't use |
|---|---|---|
| Complete stress–strain curve (with characteristic points marked) | Curve plot, several curves on the same axes, marking σci/σcd/σp | Drawing them as several separate small plots |
| Response of strength to one variable (3–5 levels) | Bar chart + error bars | Line plot (it implies continuity) |
| Many levels + a fitted relationship (≥5 levels) | Discrete points + fitted line + R² | Bar chart (it loses the trend information) |
| Full-field deformation/crack propagation | DIC contour-plot sequence (E10) | Text description only |
| AE evolution | Time series (hit rate / cumulative energy) + a dual-y plot on the same axes as stress | Cumulative curve only |
| Specimen failure mode | Photograph + sketch side by side | Photograph only |

### Figure and table self-check

- Does every curve carry n and the ID of the representative specimen?
- Are the axis ranges for the same physical quantity consistent across figures? (Inconsistency will get you asked to unify them)
- Are all symbols appearing in the figures defined in the main text or in a nomenclature? (E28 gives a complete symbol table that can serve as a model)
- Are the error bars standard deviation or standard error? This must be stated.

---

## 6. Mapping to failure modes

| Part you wrote | Matching failure mode | Main risk |
|---|---|---|
| Specimen-conditions paragraph | Failure mode 1 (Conditions not reproducible) | Any one of the eight questions missing |
| Result values | Failure mode 2 (Too few replicates, yet significance claimed) | Reporting only percentage differences |
| Curve plots and peak-strength determination | Failure mode 3 (Curves reported without definitions) | Volumetric strain missing, determination method missing |
| AE-related sections | Failure mode 4 (no screening criteria) | Threshold / sensors / RA-AF boundary missing |
| Discussion conclusions | Failure mode 6 (Conclusions overreach) | Specimen-scale conclusions extrapolated to the field |
| Wording across the whole paper | Failure mode 7 (terminology drift) | rockburst spelling, meaning of σc |

---

## 7. Pre-submission self-check list

Go through in order; if any item is a no, do not submit.

1. Which skeleton (A/B/C) does Results use? Can you say in one sentence why you chose it?
2. Are there 3–7 second-level sections, with one argument per section?
3. Are all eight specimen-condition questions answered?
4. For displacement control, are both mm/min and s⁻¹ given?
5. Is n stated for every group, and is scatter reported in one of the four acceptable formats?
6. When a difference is reported, is it larger than the group's standard deviation?
7. Do the curve plots mark σci, σcd, σp, and is εv given?
8. Is the determination method for peak strength stated?
9. Does the AE part give the preamplifier gain, threshold, number and layout of sensors, PDT/HDT/HLT, and the basis for the RA-AF boundary?
10. Do the figure and table counts fall within the measured ranges of the target journal?
11. Is the meaning of the error bars stated?
12. Is the subject of each sentence in the conclusions "specimen" or "rock mass", and is it consistent with the extrapolation limits?
13. Are terms and symbols locked per `terminology-baseline.md`?
