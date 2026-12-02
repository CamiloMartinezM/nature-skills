# paper_type: numerical (numerical-simulation rock mechanics papers)

> Applies to: manuscripts whose main evidence comes from numerical tools such as FLAC3D / PFC3D / 3DEC / UDEC / LS-DYNA / MPM / phase field / DEM, including constitutive calibration, parameter back-analysis, field-scale extrapolation, and multiscale modeling.
> Does not apply to: purely analytical solutions (use methods or research), purely experimental papers, purely monitoring papers.
> Evidence IDs resolve in `references/evidence-matrix.md`. `[Inferred]` = a general convention with no sample support.

---

## 1. Order of presentation (seven-step chain)

The credibility of a numerical paper rests entirely on "order". The measured model is E20's four-part pattern (3 model description → 4 parameter determination → 5 modeling and validation); expanding it to seven steps is more complete:

```
1. Engineering/scientific problem → why numerical modeling is necessary
2. Governing equations and choice of constitutive model → why this constitutive model and not another
3. Model setup (geometry, dimensions, element type, material zones)
4. Parameter determination (what the calibration set is, how it is calibrated, calibration table)
5. Validation (what the validation set is; it must differ from the calibration set)
6. Results and mechanism analysis (including parameter sensitivity)
7. Limitations and extrapolation limits
```

Hard constraints:
- **Step 2 cannot be skipped**. Jumping straight to "the Mohr-Coulomb model was adopted" without saying why is the most common cause of lost points.
- **Steps 4 and 5 must be separate sections**. Merging them is circular reasoning; see Section 3.
- Step 3 must give a geometry figure plus a boundary-condition figure; E13's `Fig. 1. Geometry and boundary conditions of samples` is the standard practice.

Section title wording (following E15, E20, E25): `Model calibration`, `Model calibration and verification`, `Numerical modeling and validation` — use the two words "calibration" and "validation" to make the action explicit; do not use vague wording such as "parameter selection".

---

## 2. Reporting requirements for parameter calibration

### A calibration table is mandatory

For micro-parameters (PFC/DEM) or multi-parameter constitutive models, give a calibration table that lists, for every parameter, the value, the unit, and the basis for the value.

Measured:
- E15's `Table 2` gives the micro-parameter values row by row (particle size ratio, density, stiffness ratio, tensile strength, bond strength, friction coefficient, etc.); `Table 1` gives the mean and standard deviation of the mineral grain size.
- E16 gives the complete parameter table of a dual model (parallel bond + smooth joint): bond elastic modulus, bond cohesion, bond tensile strength, bond Poisson's ratio, joint shear stiffness, joint cohesion, joint tensile strength, joint friction coefficient, joint internal friction angle.
- E25 gives a PFC calibration table: normal strength, shear strength, stiffness ratio kₙ/kₛ, elastic modulus, Poisson's ratio.

### State the calibration sequence

Do not give only the final values. E15 splits the calibration into two parts, `2.3.1 Micro-parameter and mechanical property` and `2.3.2 Hydraulic property`, mechanical first and hydraulic second; the order is the logic. E20 goes into more detail, in four steps: failure surface calibration → equation of state → dynamic increase factor (DIF) → damage parameters.

Rule: when the calibration has ≥3 steps, state for each step "which test curve fixes which parameter", forming a one-to-one mapping.

### Explain how the numerical specimen is built

E15 uses a Voronoi grain-based model and states explicitly that the mineral volume fractions and grain sizes are assigned from normal distributions, giving the mean/SD. Writing only "a numerical specimen was built" without giving the source of heterogeneity throws away reproducibility.

---

## 3. Calibration set / validation set separation (mandatory)

This is the number one reason numerical papers are rejected. Three separation schemes are acceptable:

### Option A · Separate by test type (most common)

Calibrate with uniaxial + conventional triaxial tests; validate with Brazilian splitting + dynamic tests.

Measured, E20: the KCC parameters were calibrated with uniaxial (UC) and conventional triaxial (TXC) tests and validated with Brazilian splitting (BT) and SHPB dynamic tests. **Calibration and validation use completely different test types**, which is the cleanest separation.

### Option B · Separate by data source

Calibrate with this paper's tests and validate with independent data from the literature, or the reverse.

Measured, E26 (analytical solution): threefold validation — comparison with results from numerical software, comparison with existing analytical solutions, and then a parametric study. E26 is not a numerical paper, but the idea of multiple independent validations can be transplanted directly.

### Option C · Separate by scale

Calibrate with small-scale specimens and validate with field monitoring data.

Measured, E22: the stress components computed by the large-scale model serve as the stress boundary conditions of the submodel (entry-scale), and the submodel results are then compared with field monitoring. This is the standard way to write boundary transfer in multiscale modeling — **the upper-scale result is the boundary input of the lower scale**, rather than two independent models each computing on their own.

### Counter-example (must avoid)

E16 states: "the method does not achieve the consistency of mesoscopic parameters under multiple joint angles", and "the calibration approach has certain limitations…doubts regarding the accuracy". This writes the calibration inconsistency into the limitations as a remedy; the correct approach is to separate the data sets already at the calibration stage.

### Statement template

```
Parameters were calibrated against the uniaxial and conventional triaxial
compression tests (Dataset A). The calibrated parameter set was then
applied without further adjustment to simulate the Brazilian splitting
and dynamic impact tests (Dataset B). Agreement between the predicted and
measured peak strength was within [X] %.
```

The key phrase is `without further adjustment` — this phrase is what reviewers use directly to judge whether there is circular reasoning. Without it, readers assume you adjusted the parameters again.

---

## 4. Required reporting items

### Mesh

| Required | Measured wording | Evidence |
|---|---|---|
| Element size / characteristic element length | characteristic element length 1.25 mm, a compromise between accuracy and computation time | E20 |
| Mesh independence check | two mesh sizes compared; result "almost insensitive to mesh size" | E13 |
| Element type and generation method | Voronoi grains; the background grid is used only for interpolation and stores no information | E15, E12 |

**Mesh independence: strongly recommended, but not a field convention.**

Counts: of the 35 engineering-journal samples, only 3 explicitly compared mesh independence (E12, E13, E20); of the 10 Nature Portfolio samples, **0**. N08 (FLAC3D dynamic module) gives only the model size and the mesh counts (1100 m×270 m×150 m, 322,400 elements, 340,896 nodes) and does no sensitivity study; N10 (Nature Communications, two-scale numerical) describes only the grid spacing and does no convergence study. So writing it in earns bonus points, and omitting it is not a violation.

Why it is still recommended: this is a reviewer hot spot. Follow E13 — compare two mesh sizes and state the conclusion (`almost insensitive to mesh size`); or follow E20 — run a mesh sensitivity study and give the characteristic element length (1.25 mm).

**Damping: same situation; no specific type can be required.**

Only two places in the samples give damping: E12 gives a local damping coefficient of 0.1, and N06 gives local damping αi. **Not one sample gives Rayleigh damping parameters**, and N08 and N09 do not mention damping at all. The rule can only be "state the damping type and coefficient"; it cannot say "Rayleigh should be used".

**Extra required item for Nature Communications: Code availability.**

N10 is the only one of the ten Nature-family samples that carries a `Code availability` statement (a `Data availability` statement is also needed). For NatComms / NMI with in-house code, you must provide the repository address, version number, and license; flagship journals and SciRep do not require this.

If the model includes failure/cracking, also report: the element deletion criterion and the crack representation (phase-field variable, interface elements, bond breakage).

### Boundary conditions

| Type | Measured wording | Evidence |
|---|---|---|
| Rigid-wall loading | specimen placed between two rigid walls; bottom wall fixed, top wall displaced axially | E20 |
| Displacement boundary | vertical displacement constraint on the bottom face, displacement increment applied on the top face | E13 |
| Stress boundary | stress components computed by the large-scale model used as the submodel's stress boundary | E22 |
| Consistent with the physical model | geometry, materials, boundaries, and loading procedure follow the physical similarity test exactly | E12 |

State what the boundary is in each of the three directions. Writing only "confining pressure was applied" is not acceptable, because confining pressure can be a stress boundary, a rigid wall, or servo control, and the mechanical responses differ.

### Damping and time step

- Local damping: E12 gives a damping coefficient of 0.1 and states that "the damping force is proportional to the total force and acts in the opposite direction".
- Critical time step: E12 gives the formula `t_cr = l_e / c_d` (element size / dilatational wave speed) and explains why the time step must stay below the critical value.
- **Rayleigh damping: none of the existing 35 papers gives its parameters**. So the rule can only require "state the damping type and coefficient"; it cannot require Rayleigh. If your manuscript uses Rayleigh, give the two frequencies and the target damping ratio; this is an `[Inferred]` bonus, not a hard requirement.

### Excavation/loading path

The step length of staged excavation must be given: E12 gives "5 cm excavated per step, 3.05 m in total". The loading path (stress path or displacement path) must be plottable as a polyline. For creep or coupled dynamic loading, the path must be written out stage by stage: E14 splits shear creep and impact disturbance into two loading paths and gives the parameters for each; this wording can be adopted directly.

### Physical source of constitutive parameters

Label every parameter as one of: from this paper's tests / from the literature / obtained by back-analysis / assumed. E20 states explicitly "additional TXC results for dolomite were adopted from the" cited literature — borrowed data must be labeled; this is an integrity line.

---

## 5. Parameter sensitivity analysis

### Three ways to present it

| Method | Use when | Measured |
|---|---|---|
| Option comparison table | a few discrete options (e.g., 4 hole arrangements) | E26's `5.1 Drainage hole layout options`, Options 1–4 compared item by item |
| One-factor sweep curve | a single key parameter varies continuously | E25's borehole breakout size effect |
| Feature selection / global sensitivity | many parameters (≥6) that need ranking | E18 screens the ANN inputs by correlation, then gives the table of retained parameters |

### Presentation rules

1. **Give the baseline case first, then the perturbations**. Without a baseline, sensitivity numbers are meaningless.
2. **Report only the sensitive parameters**. Reporting all parameters amounts to not having screened; E18 uses feature selection to cut the inputs from the full set to the screened set, and that step is itself a contribution.
3. Sensitivity results must fall back to engineering implications: which parameter can be adjusted, and over what range it is effective. E23's way of reporting how the pressure-relief indices change with the number and arrangement of holes is a useful reference.

### Common errors

- Writing "the sensitivity analysis shows that parameter X has the greatest influence" without giving the range of variation.
- Giving only the range-analysis table for an orthogonal test, without trend plots.
- Disposing of the sensitivity analysis in a single sentence in the Conclusion.

---

## 6. Model limitations statement

### Structural requirements

It must be an **independent subsection**; it cannot be squeezed into the last sentence of the Conclusion.

Measured models:
- E10: `4.4 Limitations and future work` (experimental paper; the structure is transferable)
- E32: `6 Discussion and Limitations`
- E15: `5.4 Limitations and extending to 3D`
- E26: lists three scope boundaries as numbered items (1)(2)(3)

### Required content (four questions)

1. **Dimensionality limits**: 2D or 3D, and what the missing dimension affects. E17 admits that true-triaxial/3D modeling takes extremely long to run and that the range of applicable boundary conditions is limited.
2. **Constitutive limits**: what the model cannot represent. E16 admits that the post-peak strength characteristics cast doubt on the reliability of the calibration.
3. **Scale limits**: the gap between the computed scale and the engineering scale. E25 admits that equipment limitations made the breakout formation mechanism unobservable.
4. **Data limits**: which kinds of data are missing. E20 admits "residual response was not registered because of laboratory limitations, post-failure behavior unknown".

### Writing pitfalls

- Using "future work" in place of "limitation". The former is a plan; the latter is an admission of boundaries. E10 and E15 both give both, but in separate sentences.
- Writing limitations as ritual modesty ("owing to the authors' limited expertise"). Engineering journals do not accept such wording.
- A limitations paragraph that contradicts the conclusion paragraph: the conclusion says "can be used for field design" while the limitations say "scale effects were not considered"; the two must be consistent — either lower the strength of the conclusion or add a scale discussion.

---

## 7. Figure-to-table ratio

Measured (for predominantly numerical papers):

| Journal | Figs | Tables |
|---|---|---|
| IJRMMS | 11–25 | 1–7 (E15's 7 tables are the upper bound for calibration-heavy papers) |
| RMRE | 7–10 | 4–5 (E16: 7 figures, 4 tables) |

The proportion of tables in numerical papers is higher than in experimental papers, because **the calibration table cannot be omitted**. Rule-of-thumb configuration:

- 1 calibration table (micro-parameters or constitutive parameters)
- 1 test matrix table (if ≥3 variables)
- 1 sensitivity results table
- everything else as figures: geometry and boundaries, mesh, stress/displacement contour plots, curve comparisons, sensitivity curves

Choice of contour plots: give at least two of the stress field, plastic zone, and displacement field; for models with failure/cracking, give the damage variable field. Contour plots of the same physical quantity under different cases must use a uniform color scale, otherwise they are not comparable.

---

## 8. Pre-submission self-check list

1. Does the paper answer "why must a numerical method be used"?
2. Is the reason for the constitutive model choice stated?
3. Does the calibration table give a value + basis for every parameter?
4. Are the calibration set and the validation set clearly different? Is `without further adjustment` written?
5. Was a mesh independence comparison done, with a conclusion given?
6. Are the boundary conditions in the three directions stated separately?
7. Are the damping type and coefficient given?
8. Is the critical time step or the time step setting explained?
9. Are the step length and path of staged excavation/loading given?
10. Is data borrowed from the literature labeled?
11. Does the sensitivity analysis have a baseline case + a range of variation + a fall-back to engineering implications?
12. Is there an independent Limitations subsection covering the four questions of dimensionality / constitutive / scale / data?
13. Is the strength of the conclusion consistent with the limitations?
14. Is the contour-plot color scale uniform within each group of figures?
