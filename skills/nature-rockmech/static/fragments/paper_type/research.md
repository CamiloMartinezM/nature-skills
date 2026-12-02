# paper_type: research (theoretical / analytical-solution rock mechanics papers)

> Applies to: manuscripts whose main evidence is analytical solutions, theoretical derivation, or mechanical models — analytical stress fields around circular/rectangular openings, analytical seepage fields, derivation of energy criteria, theoretical stability criteria, limit equilibrium analysis.
> Evidence IDs resolve in `references/evidence-matrix.md`. `[Inferred]` = no sample support.

---

## 1. Where the credibility of these papers rests

Theory papers have no test data to fall back on; their credibility rests entirely on three things:

1. **Assumptions stated clearly** — every simplifying assumption must say which physical process it excludes
2. **Independent validation** — the analytical solution must be compared with an independent source (numerical software, existing solutions, tests)
3. **Range of applicability** — state explicitly under what conditions the solution fails

Lacking any one of the three, a theory paper becomes "a mathematics exercise".

---

## 2. Structure and writing

### Number every assumption

```
The following assumptions are made:
(1) The surrounding rock is homogeneous, isotropic, and linearly elastic.
(2) The fluid is incompressible and flow obeys Darcy's law.
(3) The liner is impermeable and the drainage holes are treated as
    constant-head boundaries.
```

Follow each assumption immediately with a sentence saying "what this excludes". E26's approach is to collect the assumptions in an independent `Model assumptions` subsection, and then, in the Limitations, to state item by item which assumption restricts the range of applicability.

Measured: E26's limitations paragraph refers directly back to the assumptions:
`(1) This analytical solution applies mainly to tunnels in high-pressure water-rich areas. (2) The grounds are only considered isotropic and complex ground conditions...`

**Assumptions ↔ limitations must correspond one to one**; this is the basic skill of a theory manuscript.

### Derivations must be followable

- Define symbols at first appearance; add a nomenclature when there are more than 12 symbols (E28 has a complete symbol table)
- Do not skip key intermediate steps; where steps are skipped, write "substituting Eq. (x) into Eq. (y) yields"
- Give the boundary conditions and initial conditions in full before the derivation (E26 starts with `3.1 Conformal mapping`, fixing the geometry and boundaries first)

### Validation must be threefold and independent

E26's approach can be copied directly in structure:

```
4. Verification of the analytical solutions
4.1 Model selection
4.2 Validation against numerical software calculations
4.3 Verification against existing solutions
5. Parametric study
```

Three independent validations: numerical software, existing analytical solutions, and a parametric study. **One validation alone is not enough**, because numerical software and the analytical solution may share the same wrong assumptions.

`[Inferred]` If the target journal's page budget is tight, keep at least the two of "numerical software + existing solutions".

### The parametric study is core content, not an appendix

The value of a theory manuscript often lies in the parametric study, because it can give continuous regularities that experiments cannot. E26's `5 Parametric study` is the longest part of the whole paper, comparing drainage hole layouts (Option 1–4) option by option.

How to write it:
- Give the baseline case first, then perturb parameter by parameter
- For each parameter, give the range of variation and the corresponding response of the physical quantity
- Finally, give parameter ranges usable in engineering

---

## 3. Common failures

| Failure | Symptom | Fix |
|---|---|---|
| Assumptions not stated | Governing equations given directly | List the assumptions item by item + what each excludes |
| Single validation | Compared with numerical software only | Add existing solutions or tests |
| Nondimensionalization missing | The parameter space of the parametric study explodes | Nondimensionalize to reduce the number of independent variables |
| Conclusions overreach | Elastic solution used for deep nonlinear rock masses | State the range of applicability in the Limitations |
| No engineering landing point | Formulas but no parameter ranges | Give usable ranges in the parametric study |

---

## 4. Self-check list

1. Are the assumptions numbered item by item, and does each say what it excludes?
2. Do the assumptions and the Limitations correspond one to one?
3. Are all symbols defined? Are there more than 12?
4. Does validation have two or more independent sources?
5. Does the parametric study give a baseline case and ranges of variation?
6. Was nondimensionalization done?
7. Do the conclusions give parameter ranges usable in engineering?
8. Are ISRM suggested methods or classical solutions cited as references for comparison?
