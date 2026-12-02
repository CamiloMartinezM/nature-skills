# Failure modes in rock mechanics papers (domain overlay)

> Purpose: catch problems before reviewers raise them. Each mode gives: symptom → what reviewers will ask → fix → evidence IDs → self-check question.
> IDs resolve in `references/evidence-matrix.md`. `[Inferred]` = a general convention with no sample support.
> This file replaces the general `failure-modes.md` of `nature-polishing`, but keeps its structural convention: locate the symptom first, then change the text; do not rewrite directly.

---

## Mode 1 · Conditions not reproducible

**Symptom**: The methods paragraph says only "the specimens were loaded to failure on an RMT-150C under displacement control", with no diameter, height-to-diameter ratio, end-surface preparation, moisture condition, or control-rate value.

**Reviewers will ask**:
- What is the height-to-diameter ratio and how were the end surfaces prepared?
- Was the loading displacement-controlled or stress-controlled, and at what rate?
- What was the moisture condition, and how was saturation achieved?

**Fix**: Fill in the eight questions in Section 3 of `terminology-baseline.md` one by one. Displacement control must give mm/min; rate-dependent studies also give the converted s⁻¹.

**Evidence**: E02 gives "confining pressure applied at 0.1 MPa/s, axial load at 0.05 mm/min" and gives the machine capacity; E10 also gives `0.3 mm/min (5.0×10⁻⁵ s⁻¹)`; E28 follows ISRM for the standard dimensions and the equivalent loading rate. The counter-example is a manuscript that writes only "displacement control" without giving the rate.

**Self-check**: Give the methods paragraph to someone who has not done this experiment — can they reproduce it by following it? If not, this mode applies.

---

## Mode 2 · Too few replicates, yet significance claimed

**Symptom**: n=3 but the text says only "strength increased by 23%", with no scatter; or n=1 yet "significant" is used.

**Reviewers will ask**:
- How many specimens per condition?
- What is the standard deviation or coefficient of variation?
- Is the reported difference larger than the specimen-to-specimen scatter?

**Fix**: n=3 is the norm in rock mechanics and is acceptable, but one of the following must be given:
- Individual values listed + mean (E06: 0.78/0.85/1.26 → mean 0.96 MPa)
- Mean ± standard deviation (E28: standard deviation 17.25% / 12.07%)
- Mean + coefficient of variation (E28 reports a maximum CoV <1.51%)
- A descriptive-statistics table (E32: a seven-parameter table with Mean / Std / Min / Max)

**Evidence**: E06, E28, E32. E04 goes one step further — it writes "avoiding scatter" into the experimental design (three specimens tested at the same strain rate of 94–105 s⁻¹), which is the strongest treatment.

**Self-check**: Is the reported difference larger than the standard deviation of that group? If not, causal wording such as "increase/decrease" must not be used.

---

## Mode 3 · Curves reported without definitions

**Symptom**: Only one stress–strain curve, with no characteristic points marked; how peak strength was determined is unclear; volumetric strain is not given.

**Reviewers will ask**:
- How was peak strength determined — maximum stress or a specified strain level?
- Was the compaction stage included in the strain calculation?
- Do you report volumetric strain? Where is the dilation onset?

**Fix**:
- Peak strength: state whether the maximum value or the value at a specified strain is used (E28 gives the definition and then the value)
- Compaction stage: state explicitly whether it is included and from which point counting starts
- Volumetric strain: for conventional triaxial tests give εv = ε1 + 2ε3 (E02 writes out the formula directly)
- Characteristic points: mark the crack closure point, σci, and σcd (E02 marks point A as closure and point C as the zero-crossing of volumetric strain; E03 defines σcd as the reversal point of volumetric strain)

**Why this matters**: The core evidence in pressure-relief and rockburst studies is the **onset of dilation**, i.e., the reversal point of the volumetric strain curve. Without volumetric strain, the conclusion has no fulcrum. E03, E08, and E17 all use σcd directly as a criterion or a model threshold.

**Evidence**: E02, E03, E08, E27.

**Self-check**: Cover the curve figure and look only at the text — can you reconstruct the key points of this curve? If not, this mode applies.

---

## Mode 4 · AE data without screening criteria

**Symptom**: Writes "AE activity strengthens as stress increases" but gives no threshold value, sensor layout, denoising method, or basis for the RA–AF boundary.

**Reviewers will ask**:
- What was the detection threshold and preamplifier gain?
- How many sensors, and where were they mounted?
- How were tensile and shear events separated — what is the RA/AF boundary?
- What were PDT/HDT/HLT settings?

**Fix**: Fill in the missing items following Section 4 of `terminology-baseline.md`. The measured common defaults are a preamplifier gain of 40 dB and a threshold of 45 dB (E05, E07, and E36 agree); for the sampling rate, E05 uses 40 Msps (SHPB) and 10 Msps (conventional); E05 gives PDT 200 μs / HDT 800 μs / HLT.

The RA–AF boundary must come with a basis: E05 uses k-means clustering on the four parameters RA, AF, amplitude, and dominant frequency, which is a reproducible way of writing it. Writing only "low RA and high AF means tensile type", with no boundary-line value or clustering method, does not meet the standard.

**Evidence**: E05, E07, E09, E36.

**Self-check**: Could a reviewer rerun the AE classification using the methods paragraph you gave? If not, this mode applies.

---

## Mode 5 · Circular reasoning in numerical simulation

**Symptom**: The same set of test data is used to calibrate the constitutive parameters and then to "validate" the model; mesh, boundaries, and damping are not reported.

**Reviewers will ask**:
- Which dataset was used for calibration and which for validation?
- Is the model result independent of mesh size?
- What boundary conditions and damping were applied?
- How were the micro-parameters determined?

**Fix** (three things are mandatory):
1. **Separate the calibration set from the validation set.** E20 calibrates the KCC parameters with uniaxial and conventional triaxial tests and validates with Brazilian splitting and dynamic tests; E26 does threefold validation (numerical software / existing analytical solution / parametric study).
2. **Verify mesh independence explicitly.** E13 compares two mesh sizes and states "almost insensitive to mesh size", the only explicit statement of this kind; E20 does a mesh sensitivity study and gives a characteristic element length of 1.25 mm.
3. **Boundaries and damping must be reported.** E20 gives "two rigid walls, bottom wall fixed, top wall loaded in displacement"; E13 gives "vertical displacement constraint on the bottom face, displacement increment applied on the top face"; E12 gives a local damping coefficient of 0.1 and the critical-time-step formula; E22 gives "the stress components computed by the large-scale model serve as the stress boundary of the submodel".

**Note**: Among the existing 35 papers **not one gives specific Rayleigh damping parameters**; only E12 gives a local damping of 0.1. So the rule can only require "state the damping type and coefficient", and cannot require "Rayleigh damping must be used" — that would be `[Inferred]`.

**Evidence**: E12, E13, E20, E22, E26. Counter-example: E16 states on its own that "mesoscopic parameters are inconsistent across multiple joint angles", which shows that calibration consistency is itself an attackable point.

**Self-check**: Is the figure used for calibration the same figure used for validation? If so, this mode applies.

---

## Mode 6 · Conclusions overreach

**Symptom**: A uniaxial conclusion from a Φ50×100 mm specimen is written directly as "can be used for the design of field support parameters".

**Reviewers will ask**:
- Is the conclusion valid at field scale?
- Does the monotonic loading result apply to dynamic disturbance?
- Is the uniaxial result transferable to true-triaxial or unloading paths?

**Fix**: After each conclusion you must be able to answer "where is the boundary". Three parts:
- How far the evidence of this paper reaches (specimen scale, loading path, rate range)
- What extrapolation requires (field stress state, scale effect, dynamic disturbance)
- The parts explicitly not extrapolated (write them as a limitation, not as future work)

**Evidence**: E10's `4.4 Limitations and future work` is the structural model; also E32's `6 Discussion and Limitations`; E15's `5.4 Limitations and extending to 3D`; E26 lists three applicability boundaries in numbered form; E25 admits that equipment limitations prevented the mechanism from being studied; E17 admits that the cost of 3D modeling constrained the boundary conditions.

**Self-check**: Change the subject of the conclusion sentence from "specimen" to "rock mass" — does the sentence still hold? If not, a qualification must be added.

---

## Mode 7 · Terminology and symbol drift

**Symptom**: rockburst in the text but rock burst in figure captions; σc means UCS at one point and confining pressure at another; MPa and GPa mixed in the same table.

**Reviewers will ask**: Reviewers usually do not point these out one by one, but the decision letter will say "the manuscript requires careful language editing", which is harder to deal with than a technical objection.

**Fix**: Build the ledger following `terminology-baseline.md`: lock terms first, then symbols, then units.

**Real cases of this trap**:
- E27 has `rockburst` 25 times and `rock burst` 49 times coexisting within one paper — a real counter-example, not a hypothetical.
- σc means UCS (E10), peak strength (E28), confining pressure (E13), and critical stress at rockburst (E30) in four different papers.
- `lateral pressure` appears 12 times in E30; all the other papers consistently use `confining pressure`.

**Evidence**: E19, E21, E27, E28, E29, E30, E32, E36.

**Self-check**: Search the full text for every variant of each term; the count must be 0.

---

## Mode 8 · Numbers inconsistent across three places (table ↔ text ↔ abstract)

**Symptom**: Three manifestations, all of which a cross-check eliminates yet are the easiest to miss:

1. The abstract and the discussion give **different functional forms** (the abstract says linear, the discussion says exponential)
2. A percentage increase in the text **cannot be recalculated from the table**, or even has the opposite sign
3. The value for some case in the table goes in the **opposite** direction to the text description (the table shows a decrease, the text says an increase)

**Reviewers will ask**:
- Which is right in Table 2, D8 or D8-C?
- The abstract says linear and Section 3 says exponential; which is it?
- How was this 20.25% calculated?

Once any one of these is asked, the credibility of all the data in the paper has to be rebuilt — this hurts more than a technical objection.

**Fix**: Do one **three-way cross-check** before delivery.

```
Pass 1 (table → text)
  Can every absolute value that appears in the text be found in the same table cell?
Pass 2 (text → table)
  Can every percentage / difference / multiple that appears in the text be recalculated from two numbers in the table (difference ÷ baseline)? Is the sign direction consistent?
Pass 3 (abstract → text + discussion)
  Can every number and every functional form in the abstract be found stated the same way in the text or the discussion?
  The abstract must not contain a fit the text did not perform or a criterion the text did not give.
```

The three checks must be done by the same person, on the same version, in one sitting. Done separately, they miss things.

**Common root causes** (by frequency):
- The data table was updated while the figures were being revised, and the text was not changed to match
- Percentages used different baselines (relative to the intact specimen / relative to the drilled specimen / relative to the previous level) and the text does not say which
- The functional form was finalized in the discussion section while the abstract is still the early version

**The baseline must be stated**: Write every increase uniformly as "an increase of X% relative to XX", and fix the baseline in the table note or at its first appearance.

**Evidence**: `[Inferred]` This item is a generalization from a real manuscript check and has no sample ID (the 45 samples are published papers, in which internal inconsistencies of this kind have already been cleaned up, so they cannot be inferred from the corpus).
Positive reference: E28 uses the same baseline throughout the text when it reports CoV and SD; E32 puts all values in a statistics table (Mean/Std/Min/Max) and the text only cites them without recomputing — this is the approach least prone to error.

**Self-check**: Cover the table and recompute using only the numbers in the text; then cover the text and recompute the abstract's numbers using only the numbers in the table. It passes only if both agree.

---

## Appendix · Three red lines (specific to engineering journals)

The following three are not among the eight modes, but reviewers of engineering journals (IJRMMS / RMRE / TUST) will use them directly to judge "is this a paper we can publish?":

| Red line | Symptom | Fix | Evidence |
|---|---|---|---|
| No engineering implications | The Discussion ends at "the mechanism is revealed" | Must give usable conclusions: support parameter ranges, pressure relief borehole layout recommendations, early-warning thresholds | E23, E24, E30, E33 |
| Review-style writing mixed into a research paper | The Introduction turns into a long literature listing | Keep in the Introduction only "where is the gap"; leave the literature review to the Discussion as comparison | E19 (review format; must not be copied into a research paper) |
| Index without a definition | Uses "burst proneness index" but gives no formula or grades | Give each index its formula, the meaning of its parameters, its grading thresholds, and its literature source | E27, E28 |
