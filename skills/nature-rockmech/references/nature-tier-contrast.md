# Nature Portfolio contrast reference (not loaded by default)

> **This skill's target journals are coal-mining and rock-mechanics engineering journals** (IJRMMS, RMRE, TUST, IJMST, JRMGE), not Nature-family journals.
> Read this file only in two situations:
> 1. The user explicitly asks "how should I revise for a Nature-family journal";
> 2. Someone suggests Nature-family moves such as "cut main figures into Extended Data" or "add Here we show", and this file is needed to rebut them.
>
> Data source: the full texts of 10 Nature Portfolio papers (N01–N10); for the counting basis see Section 6 of `evidence-matrix.md`.

---

### 1a. First confirm which tier you are targeting: Nature Portfolio is not one house style

Measured across the 10 samples, Nature Portfolio has at least four tiers, and each is written differently. **Getting the tier wrong is far more serious than getting a sentence wrong.**

| Tier | Sections | Main figures | Extended Data | `we`/1k words | `here we` | Abstract opening |
|---|---|---|---|---|---|---|
| Flagship / Nature Geoscience | Unnumbered continuous narrative | **5–6** | **7–8** | **7.1–7.5** | yes | Phenomenon→gap→`Here we` |
| Nature Communications | Continuous narrative + Methods + **Code availability** | 6 | **0** | **4.4** | yes (3 times) | Same as above |
| Communications series | Has Results/Discussion/Conclusion | 7 | 0 | 2.2 | yes (1 time) | Same as above + immediate quantification |
| **Scientific Reports** | Unnumbered topical sections, no Introduction/Methods headings | **12–24** | **0** | **0.0–0.3** | **0/5 papers** | **Engineering-journal style: This study investigates…** |
| IJRMMS / RMRE / TUST | Numbered `1./1.1` | 11–25 | No such concept | 0.0–0.9 | 0 | Engineering problem first |

Rule of thumb:
- 12 or more figures, no ED, abstract written as `This study investigates` → **SciRep tier; write it as for an engineering journal**
- 6–7 figures, no ED, the second abstract sentence is a gap, has `Here we` → **NatComms or Communications tier**
- 6 figures or fewer, **has Extended Data** → **flagship tier**

**Whether Extended Data is present does not depend on "whether it is Nature-family", only on the journal.** The three flagship papers have 7–8 ED figures; NatComms, Comms and SciRep all have 0 and use Supplementary instead. So "cut figures into ED when targeting a Nature-family journal" holds only for the flagship.

Direct implications for the user:
- Submitting to **Scientific Reports** (the journal of the five pressure-relief/rockburst papers N05–N09) → write as for an engineering journal; **do not** add `Here we`, **do not** make Extended Data, and open the abstract with `This study investigates…` or `As a novel method… has been proposed`
- Submitting to **Communications Engineering / Communications Earth & Environment** → intermediate case; `Here, we demonstrate` is usable, number the sections, no Extended Data
- Submitting to **Nature Communications** → write the prose as for the flagship, the figures and tables as for the middle tier, and **a Code availability statement is mandatory** (N10 is the only one of the ten with this statement)
- Submitting to **Nature / Nature Geoscience** → everything must change: 5–6 main figures + 7–8 ED, `Here we` in the abstract, **delete the Limitations section**

---

## 1b. Three moves that convert in both directions

These three come from comparing N01–N04 with E01–E36. Adjust along these lines when retargeting; this pays off far more than editing sentences.

### Move 1 · Abstract skeleton

The Nature-family four-part structure, mappable sentence by sentence (all of N01–N04 conform):

```
① Phenomenon (1 sentence, specific, no we)
② Gap (sentences 2–3; must be a negative or restricted statement: has been limited / is not understood
   / despite many studies / remains a formidable challenge)
③ Here we + verb (show / demonstrate / use ... to show / fully describe)
④ Result (with quantification) + close (may provide / thus demonstrates / implications for)
```

When targeting an engineering journal, weaken ② (it can be merged with ① into "problem first") and change ③ to the passive voice or `This study proposes`.

Example (N04 abstract, the most engineering-flavored of the set, usable directly as a transitional model):

> `Harnessing rockburst… is a promising strategy… **However**, safely controlling this spontaneous process remains a **formidable challenge**. **Here, we demonstrate** a method that uses an ultrasonic vibration field… Quantitatively… our findings indicate a **161.7%** increase… Our work **thus demonstrates** a strategy to…`

### Move 2 · Figure and table architecture

Three ways of submitting the same work:

| Target | Main figures | Extended Data | Tables |
|---|---|---|---|
| Nature / Nat Geosci | 5–6 | 7–8 | 0–4 |
| Communications series | 7 | 0 (goes to Supplementary) | 1 |
| IJRMMS / TUST / RMRE | 11–25 | None | 0–7 |

Procedure: cutting main figures does not mean deleting content; it means moving "parameter sweeps / repeat validation / supplementary cases" wholesale into Extended Data. When converting in the reverse direction, they cannot simply be dropped; they must be promoted into the main text or compressed into tables.

### Move 3 · Handling limitations

- Submitting to an engineering journal: **gather** the qualifications scattered inside sentences **into a separate subsection**, and address the four questions (dimensionality / constitutive / scale / data) one by one
- Submitting to a Nature-family journal: **delete the Limitations section**, rewrite each boundary back into the corresponding conclusion sentence with `may` / `cannot` / `remains`, and leave no list of future work

This is the only instruction in the whole set of fragments that says "a section must be deleted", and it is easy to miss.

---
