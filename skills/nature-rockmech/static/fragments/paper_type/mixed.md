# paper_type: mixed (experiment + numerical / monitoring + back-analysis)

> Applies to: manuscripts in which two or more evidence chains carry equal weight and must interlock. This is the type closest to real workflows in this field (FLAC3D/PFC3D paired with experiments), and also the type that none of the five original values in upstream's taxonomy covers.
> Evidence IDs resolve in `references/evidence-matrix.md`. `[Inferred]` = no sample support.

---

## 1. First decide the subtype

The three subtypes have completely different narrative orders; mixing them produces a running log.

| Subtype | Structure | Dominant evidence | Measured |
|---|---|---|---|
| **M1 · experimental calibration → numerical extrapolation** | tests define the parameters → numerics extend to field scale | Experimental | E20, E25 |
| **M2 · numerical prediction → experimental validation** | the model gives the prediction first → tests check it | Numerical | E07 (4.1 uses numerics to verify mechanical behavior) |
| **M3 · field monitoring → numerical back-analysis** | field data → back-analyzed parameters → back-calculation check | Field | E21, E22 |

How to decide: ask "if only one evidence set could be kept, which one could you remove and still have a paper?" — the set that remains is the dominant one.

---

## 2. M1: experimental calibration → numerical extrapolation

### Structure

```
1. Introduction (why extrapolate: the test scale is insufficient)
2. Tests (calibration set: give all conditions, meeting the requirements of the experimental fragment)
3. Numerical model (geometry, constitutive model, boundaries, mesh)
4. Parameter calibration (one-to-one mapping: which test curve fixes which parameter)
5. Validation (the validation set must differ from the calibration set)
6. Extrapolation (field scale / other cases)
7. Limitations (the limits of the extrapolation)
```

### Key requirements

- **Steps 4 and 5 must be separate sections**, and write `without further adjustment` (see `numerical.md` Section 3)
- The test part must not be written briefly just because it is "only for calibration". E20's test section still gives the conditions of all four test types: uniaxial, triaxial, Brazilian splitting, and dynamic
- Extrapolated conclusions must be labeled "model prediction" rather than "measured"; use the wording `the model predicts`, not `the results show`

### Measured examples

E20: KCC constitutive model → four parameter groups calibrated with uniaxial and conventional triaxial tests → validation with Brazilian splitting and SHPB dynamic tests → shows that it can be generalized to numerical modeling of dolomite. Every step has independent experimental or numerical evidence; at no point does it bridge a gap with "reasonable assumptions".

E25: laboratory borehole breakout tests (providing morphology and depth) → PFC calibration table → simulation of different horizontal stresses and hole diameters → size-effect conclusion. Note that it states explicitly "what the tests cannot do (the breakout morphology at each stage)" as a limitation, rather than glossing over it.

---

## 3. M2: numerical prediction → experimental validation

### Structure

```
1. Introduction (gap: existing models have not been independently tested)
2. Model setup (including the required mesh and boundary items)
3. Predicted results (clearly labeled as predictions, no parameter tuning)
4. Experimental validation (conditions correspond one-to-one to the predicted cases)
5. Deviation analysis (how large the difference is, and why)
6. Limitations
```

### Key requirements

- **The prediction part must visibly precede the validation part**; reversing the order turns it into M1
- There must be a **deviation analysis**: do not write only "good agreement"; give the percentage difference and explain its sources
- If the validation result is unsatisfactory, keep the real result and analyze it; do not go back, tune the parameters, and then report "good agreement" — this is a variant of circular reasoning

`[Inferred]` The way reviewers judge whether an M2 is genuine is to check whether "after the parameters were fine-tuned" appears in the prediction part. If `after slight adjustment` appears in the text, it is judged to be an M1 in disguise.

---

## 4. M3: field monitoring → numerical back-analysis

### Structure

```
1. Introduction (engineering problem + field conditions)
2. Field monitoring system (equipment, layout, sampling, time window)
3. Monitoring results and phenomena (facts first, no explanation)
4. Numerical model (geometry taken from the field, boundaries taken from measured stress or displacement)
5. Back-analysis/check (use the monitoring data to back-analyze parameters or check the model)
6. Mechanism analysis (the model explains the phenomena)
7. Engineering recommendations (actionable parameters)
8. Limitations
```

### Key requirements

- **Step 3 gives facts only**. If "this indicates…" appears in the monitoring part, that is explaining too early, and it weakens the persuasiveness of the mechanism analysis that follows
- The source of the boundary conditions must be stated: E22 uses the stress components computed by the upper-scale model as the submodel's stress boundary; E21 uses measured in-situ stress
- Back-analysis must state the objective function and the convergence criterion (`[Inferred]`: not given in this batch's samples; a general requirement)
- Enough field data are needed: E24 monitors three locations at the same time (retained roadway, trial roadway, working face); single-point data are not enough to support a mechanism

### Measured examples

E22: roadway stability in two longwall mines → field monitoring (roof deformation, support response) → first compute the large-scale stope stress distribution, then use its stress components as the boundary of the roadway-scale submodel → compare simulation with measurement. **Multiscale boundary transfer** is the technical point of this paper most worth copying.

E21: rockburst in a hydropower station tunnel → microseismic monitoring system → three parameters: apparent stress / apparent volume / dominant frequency → prediction in three phases: foreshock / mainshock / aftershock → numerical simulation compared with the field damage extent. Monitoring and numerics are each independent, and they are finally aligned on the "damage extent".

---

## 5. How the two evidence sets interlock (where writing most often goes wrong)

| Interlock mode | Notes | Samples |
|---|---|---|
| Parameter transfer | tests give the parameters, numerics use them | E20, E25 |
| Boundary transfer | large-scale results serve as the small-scale boundary | E22 |
| Result alignment | the two sets independently compute the same physical quantity and the difference is compared | E21 |
| Mechanistic explanation | numerics explain the phenomena observed in tests | E07 |

**Prohibited interlock**: using numerical results to "fill in" data points missing from the experiment, and then claiming this is an experimental regularity. This is a hidden form of circular reasoning, and reviewers will ask directly "was this point measured or computed?"

Writing requirement: after each conclusion, label the type of evidence source — `measured` / `simulated` / `inferred`. This is an `[Inferred]` recommended practice, but it resolves the vast majority of confusion in one go.

---

## 6. Figure and table configuration

The figures and tables of M1/M2/M3 must make the boundary between the two evidence sets visible:

- Use different legends or line styles for experimental and numerical plots (measured curves solid, simulated curves dashed)
- Comparison plots must use the same axes and color scale
- Keep tables separate: test conditions table, calibration parameter table, validation comparison table (three tables, not merged)

Measured reference: E20 15 figures 4 tables, E25 16 figures 1 table, E21 13 figures 0 tables, E22 13 figures 0 tables.

---

## 7. Pre-submission self-check

1. Which subtype (M1/M2/M3) is this? Which evidence set is dominant?
2. Are the calibration set and the validation set clearly different?
3. Does any wording such as `after slight adjustment` appear?
4. Are the mesh, boundaries, and damping of the numerical part all given?
5. Is every conclusion labeled measured / simulated / inferred?
6. Are deviations quantified (percentage) and their sources explained?
7. Field papers: does the monitoring part give only facts, without explaining too early?
8. Multiscale: is the source of the boundary conditions stated?
9. Do the two evidence sets ever involve "using numerics to fill in experimental data points"?
10. Do the Limitations cover the boundaries of each of the two evidence sets?
