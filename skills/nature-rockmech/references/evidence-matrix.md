# Evidence matrix · 36-slot table reverse-engineered from samples

## Contents

- [1. Master table](#1-master-table)
- [2. Slot deviation log (actual content ≠ assigned slot)](#2-slot-deviation-log-actual-content--assigned-slot)
- [3. Support strength across the 12 dimensions (rechecked against actual content)](#3-support-strength-across-the-12-dimensions-rechecked-against-actual-content)
- [4. Gap list (affects fragment strength)](#4-gap-list-affects-fragment-strength)
- [5. Citation conventions](#5-citation-conventions)
- [6. Nature Portfolio contrast samples (N01–N10)](#6-nature-portfolio-contrast-samples-n01n10)

> Purpose: every writing rule in `nature-rockmech` must have a source ID in this file, or it may not be written into a fragment.
> ID = the first two digits of the file name (E01–E36). This table was extracted from the full PDF text and then checked by hand; it is not guessed from titles or abstracts.
> The extracted text is stored in `_work/txt/E?*.txt`; original page numbers can be traced back through `===== PAGE n =====`.

---

## 1. Master table

| ID | Journal / year | Type | Figs | Tables | Dimensions served | Key evidence (directly citable facts) |
|---|---|---|---|---|---|---|
| E01 | IJRMMS 2019 | Experimental · dynamic | 15 | 2 | 2 | Specimen Φ50×50 mm, L/D=1:1; roundness and end faces prepared per ISRM recommendations for dynamic testing; half-sine pulse shaper used to eliminate waveform oscillation |
| E02 | RMRE 2022 | Experimental · triaxial | 4 | 6 | 2,3,4 | Φ50×100 mm; confining pressure applied at 0.1 MPa/s, axial loading under displacement control at 0.05 mm/min; εv=ε1+2ε3 stated explicitly, with crack closure point A and zero-crossing point of volumetric strain C marked; multiple replicate specimens per condition |
| E03 | IJMST 2023 | Experimental · post-peak cyclic | 24 | 1 | 4 | σcd defined as the "reversal point of volumetric strain at the onset of dilation"; 50 mm in diameter, 102 mm long; 0.005 mm/s |
| E04 | IJRMMS 2023 | Experimental · dynamic | 14 | 1 | 1,3 | "To avoid discreteness… three specimens were tested under approximately the same strain rate (94–105 s⁻¹)" — scatter is handled in the test design rather than in the results |
| E05 | IJRMMS 2020 | Experimental · AE | 15 | 2 | 5,11 | PICO sensors, 550 kHz; preamplifier gain 40 dB; threshold 45 dB; sampling 40 Msps / 10 Msps; PDT 200 μs, HDT 800 μs, HLT; RA–AF + k-means used to classify fracture modes |
| E06 | IJMST 2020 | Experimental · coupled static–dynamic | 15 | 2 | 3,4 | Tensile strengths of the three specimens listed one by one, 0.78/0.85/1.26 MPa, then the mean, 0.96 MPa — the model format for individual values + mean |
| E07 | IJRMMS 2019 | Experimental · AE + flaws | 12 | 5 | 5,11 | 8 AE sensors; preamplifier gain 40 dB, threshold 45 dB; 0.200 mm/min; AE fractal dimension used to characterize damage |
| E08 | IJRMMS 2019 | Experimental · true-triaxial | 11 | 1 | 4 | Loaded first under stress control at 0.5 MPa/s, then switched to displacement control at 0.015 mm/min near σcd — the standard way to switch the control mode in the peak segment |
| E09 | RMRE 2018 | Short methods paper | 1 | 0 | 11 | Discusses only the F(τ) characterization of AE hit sequences; **6 pages, 1 figure, weak sample, used only for the hit definition and characterization concepts** |
| E10 | IJRMMS 2023 | Experimental · 3D cracks | 18 | 2 | 3,10 | 0.3 mm/min given together with 5.0×10⁻⁵ s⁻¹; separate subsection "4.4. Limitations and future work" — a structural model for a limitations statement |
| E11 | IJRMMS 2018 | Experimental · interface shear | 15 | 1 | 2,4 | Backfill–rock interface shear at 0.5 mm/min; curing temperature as the only variable; includes microscale analysis (XRD/SEM) and suction monitoring |
| E12 | IJRMMS 2023 | Numerical · MPM | 21 | 2 | 8,10 | Local damping coefficient 0.1; critical time step determined by the background grid size and the dilatational wave speed; **states explicitly that the boundary conditions are identical to those of the physical similarity model** |
| E13 | IJRMMS 2021 | Numerical · phase-field THM | 18 | 1 | 8 | Two mesh sizes compared, with the conclusion "almost insensitive to mesh size" — the only explicit statement of mesh-independence verification |
| E14 | IJRMMS 2024 | Experimental · shear creep | 15 | 1 | 6,10 | Coupled creep–impact loading path; gives a time-to-failure criterion |
| E15 | IJRMMS 2021 | Numerical · DEM calibration | 20 | 7 | 6,7 | Mineral grain size assigned from a normal distribution (Table 1 gives the mean and standard deviation); micro-parameter calibration table (Table 2 gives the value of every parameter); includes "5.4 Limitations and extending to 3D" |
| E16 | RMRE 2024 | Numerical · PFC calibration | 7 | 4 | 6,7,10 | Parameter calibration of the dual flat-joint + smooth-joint model; **self-reported limitation: the mesoscopic parameters are inconsistent across multiple joint angles** |
| E17 | IJRMMS 2021 | Numerical · GBM pillar spalling | 25 | 2 | 10 | Long-term strength and time-dependent spalling of pillars; self-reports that "3D modeling takes extremely long to run" and the range over which the boundary conditions apply |
| E18 | IJRMMS 2024 | Numerical · machine learning | 21 | 4 | 9 | ANN input parameters screened by correlation; the feature-selection process is presented in tables |
| E19 | JRMGE 2023 | **Review** | 36 | 3 | 11 | rockburst appears 675 times / rock burst 30 times; terminology and classification have their own section (2 Definition and classification) |
| E20 | IJRMMS 2020 | Numerical · constitutive calibration | 15 | 4 | 6,7,8 | KCC model calibrated in four steps (failure surface/EOS/DIF/damage parameters); mesh sensitivity study, characteristic element length 1.25 mm; UC uses two rigid walls, bottom wall fixed and top wall loaded in displacement |
| E21 | IJRMMS 2021 | Numerical · microseismic prediction | 13 | 0 | 6,12 | Three microseismic precursory quantities (apparent stress / apparent volume / dominant frequency) + numerical simulation compared against field failure |
| E22 | IJMST 2019 | Field + numerical | 13 | 0 | 7 | **Stress components computed by the large-scale model serve as the stress boundary conditions of the submodel (entry-scale)** — a model of how to write multiscale boundary transfer |
| E23 | IJRMMS 2019 | Experimental · pressure-relief drilling | 15 | 2 | 1,12 | Three pressure-relief evaluation indices (energy dissipation index / strength reduction index / local fracture initiation degree); coal-like similar material, W/C=0.4; two comparison groups, number of holes and arrangement |
| E24 | IJRMMS 2020 | Field · roof presplitting | 17 | 0 | 1,12 | Field test: presplitting angle and height, blasting charge and hole distance, and temporary support — the four design parameters are each reported separately |
| E25 | IJMST 2020 | Numerical · borehole breakout | 11 | 1 | 6,9 | PFC calibration table (normal/shear strength, stiffness ratio, E, ν); size effect on borehole breakout |
| E26 | TUST 2023 | Analytical · drainage relief | 14 | 2 | 7,9 | **"pressure relief" in this paper means drainage relief, not stress relief; the meaning is different, and it must not be used for pressure-relief topic fragments**; threefold validation of the analytical solution (numerical software / existing solutions / parametric study) |
| E27 | IJRMMS 2019 | Experimental · energy index | 12 | 6 | 4 | Peak-strength strain energy storage index; **within the same paper rockburst appears 25 times and rock burst 49 times — mixed terminology** |
| E28 | IJRMMS 2023 | Experimental · energy | 15 | 2 | 3,11 | Φ50×100 cylinders and 50×50×100 prisms prepared per ISRM; equivalent loading rate 1.0 MPa/s; reports a maximum CoV <1.51% and standard deviations of 17.25%/12.07% |
| E29 | RMRE 2019 | Field · precursors | 5 | 0 | 11 | Spatiotemporal-evolution precursors from microseismic and AE data; **rock burst 202 times / rockburst 7 times** |
| E30 | TUST 2020 | Field · mechanism | 25 | 1 | 11,12 | Mechanism and prevention principles of rockburst of the coupled compression–prying type; **lateral pressure appears 12 times, mixed with confining pressure** |
| E31 | IJRMMS 2022 | — | — | — | — | **PDF missing, DOI only: 10.1016/j.ijrmms.2022.105271** |
| E32 | RMRE 2025 | Numerical · classifier | 10 | 5 | 3,10 | Descriptive-statistics table of seven microseismic parameters (Mean/Std/Min/Max); separate "6 Discussion and Limitations" section |
| E33 | TUST 2019 | Field · support | 12 | 0 | 12 | Bolt-grouting reinforcement; separate subsection "3.4 Engineering advice" |
| E34 | EQREA 2021 | **Review · not Nature** | 6 | 0 | 10 | **Wrong journal: Earthquake Research Advances, not a Nature-family journal; the Nature contrast slot is still empty** |
| E35 | IJRMMS 2013 | Classic · brittleness | 15 | 0 | 11 | Unified criterion for brittleness indices; specimen size and strain measurement, and post-peak stability control, each have their own section |
| E36 | IJRMMS 2010 | Classic · true-triaxial unloading | 13 | 0 | 2,11 | Preamplifier gain 40 dB, gain 10, total amplification 1000, sampling 1 MHz; stress paths in all three directions given specimen by specimen |

---

## 2. Slot deviation log (actual content ≠ assigned slot)

This must be recorded; otherwise later work will pick the wrong sample to support a rule.

| File | Assigned slot | Actual content | Handling |
|---|---|---|---|
| E01 | A1 basic mechanics | SHPB dynamic triaxial | Reassigned to the "coupled static–dynamic loading" dimension; A1 is covered by E02/E03/E28 |
| E05 | A5 burst proneness | Effect of strain rate on AE | Reassigned to the AE dimension (5/11) + dynamic |
| E12 | B1 FLAC3D calibration | MPM strain softening | Not FLAC3D; used only for dimensions 8 (damping/time step) and 10 |
| E13 | B2 FLAC3D field | Phase-field THM | Not FLAC3D; used for dimension 8 (the only explicit statement of mesh independence) |
| E17 | B6 mesh sensitivity | GBM pillar time-dependent spalling | Not mesh sensitivity; used for dimension 10 (limitations statement) |
| E19 | B8 limitations statement | Review | Dual role: review format + the largest sample for terminology statistics |
| E21 | C2 numerical → experimental | Microseismic prediction + numerical simulation | Actually C3 (monitoring + back-analysis) |
| E23 | D1 pressure relief, laboratory | Laboratory pressure-relief drilling | **Perfect match** |
| E24 | D2 pressure-relief mechanism, numerical | Field roof directional presplitting | Actually a field type; belongs to the D4 group |
| E26 | D4 pressure relief, field | Drainage relief (seepage) | **Different meaning; must not be used for pressure-relief topic fragments** |
| E27 | D5 rockburst mechanism | Peak-strength strain energy storage index | Actually a criterion type; belongs to D6 |
| E34 | E4 Nature contrast | EQREA review | **Wrong journal; the Nature contrast is still missing** |

---

## 3. Support strength across the 12 dimensions (rechecked against actual content)

| Dimension | Strong support (quotable) | Weak support | Verdict |
|---|---|---|---|
| 1 Results ordering | E23 (two progressive groups: by number of holes → by arrangement), E24 (sections by design parameter), E06 (by variable gradient) | E10 | Sufficient |
| 2 Specimen and condition sufficiency | E01,E02,E03,E07,E08,E28,E36 | E10 | Strong |
| 3 Reporting scatter | E06 (individual values + mean), E28 (CoV+SD%), E32 (Mean/Std table), E04 (scatter controlled at the design level) | E02 | Strong |
| 4 Curves and characteristic points | E02 (εv=ε1+2ε3, closure point/zero-crossing point), E03 (σcd = reversal point of volumetric strain), E08 (control switched at σcd), E27 | E11 | Strong |
| 5 Figure-to-table ratio | E23 (15 figures, 2 tables), E24 (17 figures, 0 tables), E30 (25 figures, 1 table), E07 (12 figures, 5 tables) | E09 | Sufficient |
| 6 Model presentation order | E20 (four-step calibration), E15 (micro-parameter table), E25 (calibration table), E14 (loading path) | E21 | Sufficient |
| 7 Calibration/validation separation | E20 (UC/TXC for calibration, BT/dynamic for validation), E22 (submodel boundary transfer), E15,E25,E26 (threefold validation) | — | Strong |
| 8 Mesh/boundary/damping | E13 (the only explicit mesh-independence check), E12 (local damping 0.1 + critical time step), E20 (rigid walls + characteristic element length) | E17 | **Weak: no paper gives Rayleigh damping parameters** |
| 9 Parameter sensitivity | E26 (comparison of drainage-hole layout options), E18 (feature screening), E25 (size effect) | E23 | Sufficient |
| 10 Limitations statement | E10 (separate subsection 4.4), E32 (6 Discussion and Limitations), E15 (5.4), E16, E26 (numbered), E17, E20 | E25 | Strong |
| 11 Terminology consistency | E19 (675:30), E21 (149:0), E32 (181:3), E27 (25:49 mixed), E29 (7:202), E30 (20:172 + lateral pressure), E36 (13:31) | E09 | Strong (supports quantitative conclusions) |
| 12 Engineering-implication landing point | E33 (3.4 Engineering advice), E23 (pressure-relief indices → field application), E24, E30 (prevention principles) | E21 | Sufficient |

---

## 4. Gap list (affects fragment strength)

1. **E31 has no PDF** (IJRMMS 2022, mechanics and energy of coal at different mining depths). It affects the sample size for dimension 11 but not the direction of the conclusion.
2. **E34 is the wrong journal** (EQREA review, not Nature-family). This gap was partly closed on 2026-11-30 with the four Nature-family samples N01–N04; see Section 6. However, two kinds of Nature-family samples, "numerical-led" and "pressure-relief topic", are still missing.
3. **No sample for dimension 8 reports Rayleigh damping.** E12 gives only local damping 0.1. The rule can say only "the damping type and coefficient must be stated", not "Rayleigh damping should be used".
4. **E26 semantic conflict.** In this TUST paper, pressure relief = drainage relief. If it were mistaken for a stress-relief sample, the argument structure of a seepage analytical solution would be taken for the norm of a pressure-relief paper.
5. **E09 is a 6-page short methods paper**, so its figure-to-table ratio and Results organization are unusable; only the hit-characterization concept is kept.

---

## 5. Citation conventions
Citation format inside fragments: `[E23]`. Several at once: `[E07,E08,E36]`.

Assertions without an ID are not allowed. If a rule rests only on my experience with no sample behind it, write it as:

```
[Inferred] No sample supports this; it is a general engineering-writing convention.
```

Entries marked `[Inferred]` are listed separately in the acceptance checklist, and the user decides whether to keep or delete them.

---

## 6. Nature Portfolio contrast samples (N01–N10)

On 2026-11-30, 10 Nature Portfolio papers were added in three batches. IDs are fixed by the order of intake, and **new ones are only appended, never renumbered** (the mapping is in `_work/nature_txt/_nature_map.json`).

**The most important conclusion: Nature Portfolio is not one writing style but four tiers.** Measuring all ten papers with the single yardstick of "Nature-family" will go wrong from the start.

### 6.1 Samples

| ID | Batch | Journal / year | Topic | Main figures | Extended Data | Tables | Section style |
|---|---|---|---|---|---|---|---|
| N01 | 1 | Nature Geoscience 2023 | Fault topography controls fault strength and the rupture process | 6 | 8 | 2 | Continuous narrative, with only Methods / Data availability |
| N02 | 1 | Nature 2025 | How frictional rupture and earthquakes nucleate and evolve | 5 | 7 | 0 | Continuous narrative |
| N03 | 1 | Nature 2025 | Seemingly stationary frictional interfaces are sliding and healing | 5 | 8 | 4 | Continuous narrative |
| N04 | 1 | Communications Engineering 2026 | Rockburst-inspired high-frequency particle impact for directional rock breaking | 7 | 0 | 1 | Has Results / Discussion / Conclusion / Methods |
| N05 | 2 | Scientific Reports 2025 | Mechanism and application of pressure relief roadways for preventing rockburst | 22 | 0 | 4 | Unnumbered topical sections |
| N06 | 2 | Scientific Reports 2025 | Pressure-relief response and limits of triple boreholes under mining-induced loading (theory + tests + PFC3D + FLAC3D) | 16 | 0 | 6 | Unnumbered topical sections |
| N07 | 2 | Scientific Reports 2026 | Parametric study of parallel long-distance large-diameter boreholes (LDBP) | 12 | 0 | 1 | Unnumbered topical sections |
| **N08** | **3** | **Scientific Reports 2025** | **Static and dynamic load characteristics under the influence of faults and the mechanism of rockburst induction (FLAC3D dynamic module, whole-process numerical)** | **12** | **0** | **1** | **Unnumbered topical sections** |
| **N09** | **3** | **Scientific Reports 2025** | **Energy-driven failure mechanism of surrounding rock in mining-affected roadways and classified control (FLAC3D + field verification)** | **24** | **0** | **3** | **Unnumbered topical sections** |
| **N10** | **3** | **Nature Communications 2025** | **Shear localization controls earthquake dynamics (two-scale numerical coupling from submillimeter to kilometer)** | **6** | **0** | **1** | **Continuous narrative + Methods + Code availability** |

Gaps closed by the third batch:
- **Flagship-tier numerical sample** → N10 (purely numerical, two-scale coupling, *Nature Communications*)
- **Rockburst numerical type** → N08 (fault-slip rockburst, FLAC3D dynamic module)
- **Energy-driven + classified control** → N09 (FLAC3D + field verification, complementary to N06)

### 6.2 Quantitative comparison (same script, same counting basis)

| Metric | N01 | N02 | N03 | N04 | N05 | N06 | N07 | **N08** | **N09** | **N10** | 35 engineering papers |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Word count | 11347 | 11939 | 10334 | 8463 | 5772 | 7205 | 8266 | 5424 | 8173 | 9805 | 5.1k–14.6k |
| `we`/`our` (per 1,000 words) | 7.1 | 7.5 | 7.1 | 2.2 | 0.2 | 0.3 | 0.1 | **0.0** | **0.0** | **4.4** | 0.0–0.9 |
| `here we` | 4 | 2 | 3 | 1 | 0 | 0 | 0 | **0** | **0** | **3** | 0 (all 35 papers) |
| `for the first time` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `novel` | 0 | 0 | 0 | 6 | 4 | 0 | 1 | 0 | 0 | 0 | 0–3 (E19 review: 9) |
| `limitation` | 1 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | Most have a separate section |
| Main figures | 6 | 5 | 5 | 7 | 22 | 16 | 12 | **12** | **24** | **6** | 11–25 |
| Extended Data | 8 | 7 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | No such concept |
| Tables | 2 | 0 | 4 | 1 | 4 | 6 | 1 | 1 | 3 | 1 | 0–7 |
| Supplementary | 16 | 0 | 12 | 10 | — | — | — | 0 | 0 | **4** | No such concept |
| Code availability | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **2** | No such concept |

**How to read it**: on all language metrics, the five SciRep samples N05–N09 fall within the engineering-journal range; N10's prose features (`we`/1k words 4.4, `here we` 3) fall in the flagship tier, but its figure and table configuration (6 figures, 0 ED) falls in the middle tier.

### 6.3 Four-tier table (the most important table in this document)

| Tier | Samples | Sections | Main figures | Extended Data | Supplementary material | `we`/1k words | `here we` | Abstract skeleton |
|---|---|---|---|---|---|---|---|---|
| **Flagship / Nature Geoscience** | N01–N03 | Unnumbered continuous narrative, with only Methods + Data availability | **5–6** | **7–8** | Supplementary | **7.1–7.5** | yes | Phenomenon → gap → `Here we` → result → bounded close |
| **Nature Communications** | N10 | Continuous narrative + Methods + **Code availability** | 6 | **0** | Supplementary | **4.4** | yes (3 times) | Same as above |
| **Communications series** | N04 | Has Results / Discussion / Conclusion / Methods | 7 | 0 | Supplementary | 2.2 | 1 | Same as above; `Here, we demonstrate` is immediately followed by quantification |
| **Scientific Reports** | N05–N09 | Unnumbered **topical** sections (Theoretical analysis / Numerical simulation / Discussion / Conclusions), with no Introduction or Methods headings | **12–24** | **0** | No convention of separate supplementary material | **0.0–0.3** | **0/5** | Engineering-journal style: `This study investigates…` / `This article adopts the method of numerical simulation…` / `To address the challenge…, this study proposes…` |
| **Engineering journals** | E01–E36 | Numbered `1.` / `1.1` | 11–25 | No such concept | Supplementary | 0.0–0.9 | 0/35 | Engineering problem first or gap first |

**Three corollaries:**

1. **Whether a paper has Extended Data does not depend on "whether it is Nature-family"**, only on the journal. The three flagship papers have 7–8 ED figures; NatComms, Comms and SciRep all have 0 and use Supplementary instead. So "cut figures into ED when targeting a Nature-family journal" holds only for the flagship.
2. **The dividing line in prose tone is `here we`**: the flagship and NatComms both have it (3–4 times), the Communications series 1 time, SciRep 0/5, engineering journals 0/35.
3. **SciRep and engineering journals are almost the same in structure**; the only visible difference is that SciRep allows `novel` (N05 uses it 4 times, N07 once; engineering journals mostly 0).

Rule of thumb:
- 12 or more figures, no ED, abstract written as `This study investigates` → **SciRep tier; write it as for an engineering journal**
- 6–7 figures, no ED, the second abstract sentence is a gap, has `Here we` → **NatComms or Communications tier**
- 6 figures or fewer, **has Extended Data** → **flagship tier**

### 6.4 Four rules and their scope

**Rule N-1 · Four-part abstract skeleton — applies to the flagship, NatComms and Communications tiers**

| Position | N01 | N02 | N03 | N04 | N10 |
|---|---|---|---|---|---|
| ① Phenomenon | Faults are rarely completely smooth… | Frictional motion is mediated by… | Frictional interfaces are found in… | Harnessing rockburst… is a promising strategy… | Earthquakes are produced by the propagation of rapid slip… |
| ② **Gap** | has been **limited** due to a lack of in situ observations | the nucleation process … is **not understood** | **despite** many studies suggesting that this concept is outdated | **However** … remains a **formidable challenge** | Energy dissipation is dictated by… which is itself the result of feedbacks… (treats mechanistic uncertainty as the gap) |
| ③ **Here we** | Here we **use** … to **show** | Here we **fully describe** | Here we **show** that | Here, we **demonstrate** a method | Here, we **numerically simulate** … and **show** that |
| ④ Result | larger stress drop | well-defined stress threshold | rates down to 10⁻¹² m s⁻¹ | **161.7%** increase at 80 MPa | fracture energy substantially smaller than predicted; a unique scaling law |
| ⑤ Close | has important implications for… | The theory **may provide** a new framework | hence their hazard | **thus demonstrates** a strategy to… | Our results **indicate** that earthquakes are likely to be… |

**Does not apply to**: N05–N09 (SciRep), none of the five has `Here we`. Examples of first sentences: `As a novel method of preventing rock burst, pressure relief roadway has been proposed…` (N05), `This study investigates the response characteristics…` (N06), `To address the challenge of coordinating…, this study proposes…` (N07), `The fault slip type rockburst has the characteristics of…` (N08), `The energy evolution of surrounding rock under mining influence has a crucial impact…` (N09).

**Rule N-2 · Figure and table architecture — follow the 6.3 tiering**

**Rule N-3 · Handling limitations: no separate section, bounds set inside sentences — applies to the flagship tier only**

The three flagship papers use `limitation` once in total, have no Limitations subsection, and set bounds with `may` (4–13 times) and `cannot`/`remains`.
**Does not apply to**: in N06 (SciRep) `limitation` appears 4 times, close to engineering journals; N05 and N07–N10 have 0 occurrences but also no bounding sentences, which means the limitations were **not written** and cannot serve as a model.

**Rule N-4 · Numerical papers submitted to Nature Communications need Code availability (new)**

N10 has `Code availability` in 2 places, `Data availability` in 1 place, and `Peer review` in 3 places (the peer-review file is published with the paper). Of the ten papers, only N10 has Code availability.

Writing instruction: when submitting to Nature Communications / Nature Machine Intelligence with numerical code, a Code availability statement (repository address + version + license) is mandatory; neither the three flagship papers nor the five SciRep papers have this requirement.

### 6.5 One earlier claim that must be corrected

The previous version of `elsevier-rockmech.md` and Section 5.3 of the handover notes both stated: "Nature-family novelty wording = `for the first time we reveal`".

**Measured: `for the first time` appears 0 times in the 10 Nature Portfolio papers, and likewise 0 times in the 35 engineering-journal papers. This phrase has no sample support and has been deleted.**

What really distinguishes the journal tiers is: first-person density (7.1–7.5 / 4.4 / 2.2 / 0.0–0.3 / engineering journals 0.0–0.9), the presence or absence of `here we`, and the ratio of main figures to Extended Data.

### 6.6 Gap status

Closed:

| Original gap | Closed by |
|---|---|
| No Nature-family contrast sample | N01–N04 |
| No Nature-family pressure-relief topic sample | N05, N07 |
| No Nature-family numerical-led sample | N06 (theory + tests + PFC3D + FLAC3D), N10 (purely numerical, two-scale) |
| No numerical sample in the flagship/high-bar tier | N10 (Nature Communications) |
| No rockburst numerical sample | N08 (fault-slip, FLAC3D dynamic module) |

Still open:

1. **All five SciRep-tier papers come from the same journal.** The npj series and Communications Earth & Environment are still unmeasured, so those two cells remain `[Sample pending]`.
2. **The flagship (Nature / Nat Geosci) itself still has no pressure-relief topic.** N10 is fault mechanics in NatComms, neither a flagship journal nor about pressure relief. If you really aim at the main Nature journal with a pressure-relief paper, there is still no model.
3. **An alternative explanation for `for the first time`**: all 45 papers have 0 occurrences, which may simply be a habit of this field. Not writing this rule is actually safer.

### 6.7 Mesh independence: the whole field does not report it

Counted `grid independen|mesh independen|mesh sensitiv|mesh convergence|insensitive to mesh|element size`:

- 35 engineering-journal papers: **3 papers** (E12, E13, E20)
- 10 Nature Portfolio papers: **0 papers**

N08 gives only the model size and mesh counts (1100 m×270 m×150 m, 322,400 elements, 340,896 nodes) and does no sensitivity analysis; N10 only describes the grid spacing Δyj and does no convergence study.

So the rule in `numerical.md` that "mesh independence must be verified explicitly" is stronger than the practice of the whole field and has been downgraded to a recommendation. The same applies to damping: N08/N09 do not mention damping at all; only N06 gives the local damping αi.

### 6.8 Side-by-side comparison of the five SciRep pressure-relief/rockburst samples (for the topic file)

| ID | Evidence mix | Abstract first-sentence type | Landing point | Transferable lesson |
|---|---|---|---|---|
| N05 | Theory + numerical + field | `As a novel method… has been proposed` | Integrated prevention and control scheme + six percentages | The abstract may stack several percentages |
| N06 | Theory + tests + PFC3D + FLAC3D | `This study investigates…` | Basis for borehole design | **Mixed-type abstract: one sentence per body of evidence** |
| N07 | Theory + numerical | `To address the challenge of coordinating…` | Optimal location + field identification method (drilling-cuttings method) | **An optimization conclusion should come with an index that can be judged in the field** |
| N08 | **Purely numerical** (FLAC3D dynamic module) | `The fault slip type rockburst has the characteristics of…` | Reference for risk assessment and safe-mining design | The abstract of a purely numerical paper can report only the mechanism and quantitative results, with no tests |
| N09 | FLAC3D + field verification | `The energy evolution … has a crucial impact` | Classified control technology (dual criteria K and V) + field verification at two mines | **A three-part landing point: criterion + classification + technology matched to each class** |
