# Appendix A — Prompt Library

## Contents

- [Overview table](#overview-table)
- [Step 1 — Define the Research Search Space](#step-1--define-the-research-search-space)
- [Step 2 — Map the Research Landscape](#step-2--map-the-research-landscape)
- [Step 3 — Find Unresolved Research Problems](#step-3--find-unresolved-research-problems)
- [Step 4 — Map Observable Evidence](#step-4--map-observable-evidence)
- [Step 5 — Generate Candidate Research Questions](#step-5--generate-candidate-research-questions)
- [Step 6 — Attack the Ideas](#step-6--attack-the-ideas)
- [Step 7 — Test PhD and Personal Feasibility](#step-7--test-phd-and-personal-feasibility)
- [Step 8 — Build the Final Shortlist](#step-8--build-the-final-shortlist)

> **Purpose**: Provides prompts that can be copied and pasted directly to an agent for every step (Steps 1–8) of the topic-selection workflow for social-science master's and doctoral students; each prompt comes with metadata fields and a verbatim body.
> **When to load**: When carrying out the corresponding step (the stages involving topic development, literature mapping, argument organization, and academic expression), pick the matching prompt for that step, then copy and run it.

## Overview table

| Prompt name (verbatim) | Step | When to use | Input requirements | Stop condition | What to save |
| --- | --- | --- | --- | --- | --- |
| Interest Mapper | Step 1 — Define the Research Search Space | Break an interest, broad topic, or tentative question down into a bounded research search space; do not generate candidate research questions at this point | Entry mode, phenomenon/process, source of interest, known objects of study/materials/contexts/time, exclusions and hard constraints, biggest question | Stop once you have the research search space and the Step 1 Gate | A one-page Research Search Space: concept boundaries, alternative terms, objects of study/materials, context, time, scale, exclusions, hard constraints, items to be decided, and the Gate |
| Research Landscape Mapper — QUICK RUN | Step 2 — Map the Research Landscape | First look at whether the field shows a structure worth searching in depth; run this one first, and use Deep Run only if the result is PASS and the student is willing to continue | Tentative search space from Step 1, core concepts and the differences between them, objects of study/materials/context/time and scale, known alternative terms/literature/materials | Stop once you have the lightweight research landscape and the Quick Run Gate | Search language, problem families, explanations/theories, counterevidence, key sources and evidence levels, boundaries, unknowns, and the Quick Run Gate |
| Research Landscape Mapper — DEEP RUN | Step 2 — Map the Research Landscape | Only when the Quick Run result is PASS and the student decides to continue; build an in-depth landscape organized by problems/explanations/debates | Step 1 search space, Quick Run concepts/search terms/problem families/counterevidence/key unknowns, exclusions, seed sources, the initial explanation to be challenged | Stop once you have the complete Research Landscape Map and the Step 2 Gate | Research landscape, key-source table and evidence levels, search boundaries, failed searches, revision of the initial idea, and the Step 2 Gate |
| Unresolved Problem Finder | Step 3 — Find Unresolved Research Problems | After the Step 2 landscape passes, turn contradictions/failed explanations/measurement or timing problems into explicit knowledge uncertainty; still do not write the final research-question wording | Research search space and landscape summary, robust findings/debates/competing explanations, measurement/time/scale/method limitations, evidence levels and search boundaries of key sources, what the student most wants to understand | Stop once you have 3–7 unresolved problems that have passed the four-question test and the Step 3 Gate | Unresolved Problem Cards (passed or awaiting revision), closest prior studies and evidence levels, reasons for elimination, items needing human judgement, and the Step 3 Gate |
| Evidence Mapper — QUICK RUN | Step 4 — Map Observable Evidence | Initial screen of 2–4 evidence routes that might make the core problem observable; move to Deep Run only if at least one is worth verifying | Priority unresolved problem, explanations/meanings/processes to be distinguished, what must be observed, known sources, boundaries on location/language/time/budget/access/ethics/safety | Stop once you have 2–4 screened routes and the Quick Run Gate | Evidence route summary table, each route's claim ceiling, evidence state, key unknowns, minimal verification action, and the Quick Run Gate |
| Evidence Mapper — DEEP RUN | Step 4 — Map Observable Evidence | Only after the Quick Run result is PASS: verify in depth 1–3 surviving evidence routes | Unresolved problem and what must be observed, explanations/processes to be distinguished, unit/time/scope, the 1–3 routes kept after the Quick Run and their states, boundaries on access/ethics/safety/language/budget/skills | Stop once you have 1–3 routes verified in depth and the Step 4 Gate | Evidence Map: route states, fit judgements, claim ceilings, source bias, key unknowns, verification actions, stop conditions, and the Step 4 Gate |
| Candidate RQ Generator | Step 5 — Generate Candidate Research Questions | After Step 4 passes, use the three routes to generate 6–12 candidates that can be attacked; do not prove novelty/PhD feasibility/final priority | Tentative research search space, 1–3 priority unresolved problems with their four-question summaries, surviving evidence routes/states/claim ceilings, competing explanations or mechanisms, hard constraints, the original wording of the existing question for Mode C (if any) | Stop once you have 6–12 Candidate RQ Cards and the Step 5 Gate | All Candidate RQ Cards, handling of pseudo-variants, failed generation routes, assumptions/unknowns, and the Step 5 Gate |
| Academic Survival Triage — QUICK RUN | Step 6 — Attack the Ideas | Optional first-pass load reduction; find obvious serious academic flaws among the 6–12 candidates; cannot replace the Deep Run for surviving candidates | All Candidate RQ Cards, key sources from Steps 2–5 and their evidence levels, search boundaries and obvious omissions, the objections the student worries about most | Stop once you have a preliminary academic disposition for each candidate and the Deep Run list | Closest prior work and evidence levels, initial screen for serious flaws, dispositions, revision/verification actions, and the Quick Run Gate |
| Novelty Skeptic + Reviewer 2 — DEEP RUN | Step 6 — Attack the Ideas | Attack in depth the candidates that survived the Quick Run or have already been reworked; best run in a new conversation that took no part in the Step 5 generation | Candidate RQ Cards kept after the Quick Run, completed reworks, key sources/closest prior work/evidence levels, search boundaries/failed searches/obvious omissions | Stop once you have the Novelty Audit, the Reviewer 2 Sheet, the final academic disposition, and the Step 6 Gate | For each candidate: closest prior work, seven-dimension attack, strongest objection, counterevidence, hidden assumptions, claim ceiling, revision path, disposition, and the Step 6 Gate |
| PhD Feasibility Triage — QUICK RUN | Step 7 — Test PhD and Personal Feasibility | Optional first-pass load reduction; check the hard thresholds and key dependencies first; do not produce a full yearly plan; cannot replace the Deep Run for surviving candidates | Candidates that survived Step 6 or have been reworked, core knowledge problem and claim ceiling, evidence routes and states, known access/ethics/safety/skills/time/supervision conditions, risks or burdens the student cannot accept | Stop once you have the eight hard thresholds, the key verification actions, the fatal failure condition, and the Deep Run disposition | Hard-threshold states and basis, evidence and claim checks, key unknowns, minimal verification actions, minimum viable study outline, fatal failure condition, and the Quick Run Gate |
| Feasibility Auditor + PhD Scope Auditor — DEEP RUN | Step 7 — Test PhD and Personal Feasibility | Only for candidates that received ENTER DEEP RUN in the Quick Run; build a complete PhD and personal feasibility dossier | Candidate question/Step 6 result/Quick Run hard thresholds, evidence routes/states/claim ceilings, preliminary design, access/ethics/safety/skills/time/funding/life boundaries, known supervision and institutional resources, the student's long-term interests and the capabilities they want to develop | Stop once you have the complete PhD Feasibility Dossier, the disposition, and the Step 7 Gate | Hard thresholds, minimum viable study, reality check, PhD scale, 12-month dependencies, training/supervision needs, personal boundaries, fatal failure condition, disposition, and the Step 7 Gate |
| Topic Comparator + Topic Card Builder | Step 8 — Build the Final Shortlist | Only for directions that have passed Step 6 and Step 7; keep at most three directions, present the trade-offs, and do not choose an automatic winner | Each candidate's Candidate RQ Card, Step 6 strongest objection and disposition, Step 7 hard thresholds/disposition/fatal failure condition, the student's non-negotiable boundaries/affordable burdens/long-term knowledge interests, the current decision timeline | Stop once you have a shortlist of at most three directions, a score-free comparison matrix, Topic Cards, and the Step 8 Gate | Shortlist eligibility, reasons for not being shortlisted, the Final Topic Comparison Matrix, a PhD Topic Card for each finalist, the decisive next step, and the Step 8 Gate |

---

## Step 1 — Define the Research Search Space

#### Interest Mapper

- **When to use it**: Use it to break an interest, a broad topic, or a tentative question down into a bounded research search space. No candidate research questions are generated at this point.
- **Required input**:
  - The current entry mode;
  - The phenomenon or process of interest;
  - The personal source of interest;
  - Known objects of study, materials, contexts, and time periods;
  - Exclusions and practical hard constraints;
  - The biggest current question.
- **Stop condition**: Stop once you have the research search space and the Step 1 Gate.
- **What to save**: Save a one-page Research Search Space: concept boundaries, alternative terms, objects of study/materials, context, time, scale, exclusions, hard constraints, items still to be decided, and the Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
I am using Codex to design a possible PhD research direction. For now, complete only the "research search space" step; do not generate candidate research questions.

My entry mode:
[Mode A / Mode B / Mode C]

My current input:
- Phenomenon, process, or topic of interest: [fill in]
- Why I keep caring about it: [fill in]
- Participants, populations, organizations, or materials I have thought of: [fill in or "unsure"]
- Places, institutions, or historical contexts that may be relevant: [fill in or "unsure"]
- Time range or process of change I care about: [fill in or "unsure"]
- Concepts, theories, or literature I have already encountered: [fill in or "unsure"]
- What I explicitly do not want to study: [fill in]
- Practical hard constraints, including language, location, time, budget, permissions, ethics, and skills: [fill in or "unsure"]
- My biggest current question: [fill in]

Task:
1. Break the core expression down into distinct phenomena, processes, experiences, meanings, or relationships, and point out which meanings must not be used interchangeably.
2. Provide the adjacent concepts and alternative expressions that later searches may need, and explain how each differs from the core interest.
3. List separately the possible options for participants/materials, context, time, and scale of analysis.
4. Identify the directional, causal, value, or methodological assumptions that are already implicit in what I have said.
5. Propose 2–4 boundary options for the research search space, and explain for each what it keeps, what it excludes, and what it might miss.
6. Based on my interests and hard constraints, form a tentative search space, but list explicitly what I still need to decide.

Prohibited:
- Do not generate PhD research questions, titles, or hypotheses.
- Do not claim that a research gap or novelty exists.
- Do not default to quantitative, qualitative, causal, or any other particular method.
- Do not treat a dataset, corpus, or method as a research question just because it is easy to obtain.
- Do not present my personal interest as already-proven scholarly importance.

Evidence and verification requirements:
- This stage is mainly about conceptual clarification and boundary design.
- If you use external sources to clarify terminology, give the source and state whether it is a bibliographic record, an abstract, full text, or a primary/official source.
- Mark unverified disciplinary judgements "to be verified"; do not fabricate representative literature.

Output in the following format:
A. The core of my interest, restated in 2–3 sentences
B. Concept/phenomenon breakdown table
C. Adjacent concepts and alternative search terms
D. Options for participants or materials, context, time, and scale
E. Implicit assumptions and risks
F. 2–4 boundary options
G. Suggested tentative research search space
H. Explicit exclusions
I. Items I still need to decide
J. Gate recommendation: PASS / REVISE / STOP, with reasons

Stop condition:
Output up to the research search space and the Gate, and stop there. Do not map the full literature landscape, and do not generate candidate research questions.
```

> **Placeholder notes**: `[Mode A / Mode B / Mode C]`, `[fill in]`, `[fill in or "unsure"]`

---

## Step 2 — Map the Research Landscape

#### Research Landscape Mapper — QUICK RUN

- **When to use it**: Use it the first time you look at a field, to see whether it shows a structure worth searching in depth. Run this one first; use the Deep Run only if the result is PASS and the student is willing to continue.
- **Required input**:
  - The tentative research search space from Step 1;
  - Core concepts and the differences between them;
  - Objects of study, materials, context, time, and scale;
  - Known alternative terms, literature, or materials.
- **Stop condition**: Stop once you have the lightweight research landscape and the Quick Run Gate.
- **What to save**: Save the search language, problem families, explanations/theories, counterevidence, key sources and their evidence levels, boundaries, unknowns, and the Quick Run Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
Run a lightweight "research landscape" scan for my PhD topic exploration. The goal is to judge whether this field is worth an in-depth search, not to generate research questions and not to complete a systematic review.

My research search space:
[paste the tentative research search space from Step 1]

Core concepts and known differences:
[fill in or "unsure"]

Possible populations, participants, organizations, or materials:
[fill in or "unsure"]

Context, time, and scale:
[fill in or "unsure"]

Alternative terms, literature, or materials I already know:
[fill in or "none"]

Task:
1. Propose at least three groups of search terms for the core phenomenon, including different terminology and the expressions used in adjacent literatures.
2. Use a bounded preliminary search to identify 3–5 main problem families and 2–4 sets of common explanations or theories.
3. Look for at least one contradictory result, null result, reverse relationship, or alternative explanation that would weaken the initial idea.
4. Select no more than five sources that best illustrate the structure of the field, and explain what judgement each source supports.
5. Identify one important population/context/time/scale boundary, and one thing that is still unclear after this round.
6. Judge whether it is worth moving on to the Deep Run.

Prohibited:
- Do not generate candidate research questions, titles, or hypotheses.
- Do not summarize the papers one by one.
- Do not look only for material that supports my starting point.
- Do not write "not found in this round" as "no research exists".
- Do not claim that the search is comprehensive, and do not fabricate citations or results.

Evidence and verification requirements:
- Give a DOI or stable link for each key source.
- State which level each source was verified to: METADATA ONLY, ABSTRACT LEVEL, FULL-TEXT LEVEL, or PRIMARY/OFFICIAL.
- Abstract level can support only preliminary judgements; write "unknown" for anything that cannot be verified.
- Briefly record the search date, the main term groups, and obvious omissions.

Output in the following format:
A. Three or more groups of search language
B. 3–5 main problem families
C. 2–4 sets of common explanations or theories
D. At least one contradiction, null result, reverse relationship, or alternative explanation
E. No more than five key sources and their evidence levels
F. One important boundary
G. One key unknown
H. One challenge to the initial idea
I. Quick Run Gate: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the lightweight map and the Quick Run Gate are complete. Do not do comprehensive citation tracing, and do not move on to candidate questions or an evidence audit.
```

> **Placeholder notes**: `[paste the tentative research search space from Step 1]`, `[fill in or "unsure"]`, `[fill in or "none"]`

#### Research Landscape Mapper — DEEP RUN

- **When to use it**: Use it only when the Step 2 Quick Run result is PASS and the student personally decides to continue. Use it to build an in-depth landscape organized by problems, explanations, and debates.
- **Required input**:
  - The Step 1 research search space;
  - The Quick Run's concepts, search terms, problem families, counterevidence, and key unknowns;
  - Explicit exclusions;
  - Seed sources;
  - The initial explanation to be challenged.
- **Stop condition**: Stop once you have the complete Research Landscape Map and the Step 2 Gate.
- **What to save**: Save the research landscape, the key-source table with evidence levels, the search boundaries, failed searches, the revision of the initial idea, and the Step 2 Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
The Step 2 Quick Run has received PASS, and I have decided to continue. Map an in-depth "research landscape" for my PhD topic exploration, rather than generating research questions or writing a traditional literature review arranged paper by paper.

My research search space:
[paste the tentative research search space from Step 1]

Core concepts and known differences:
[fill in]

Possible populations, participants, organizations, or materials:
[fill in or "unsure"]

Context, time, and scale:
[fill in or "unsure"]

Adjacent concepts and alternative search terms:
[fill in]

Explicit exclusions:
[fill in]

Seed literature or materials already read:
[fill in titles, DOIs, links, or "none"]

Relationships or explanations I currently suspect:
[fill in; treat it as a hypothesis to be challenged]

Task:
1. Develop a bounded search strategy that covers core terms, alternative terms, and important adjacent literatures.
2. Search using reliable scholarly sources; where necessary, trace forward, backward, or to adjacent works from key literature.
3. Organize the results by problem families, theories, mechanisms, debates, common evidence, mainstream methods, relatively robust findings, and important boundaries.
4. Search specifically for, and retain, contradictory results, null results, reverse relationships, and alternative explanations.
5. Explain whether apparently contradictory results might stem from differences in constructs, samples, materials, time, scale, or methods.
6. Mark the judgements that remain unverified and the parts not covered in this round.

Prohibited:
- Do not generate candidate research questions, titles, or hypotheses.
- Do not write the review in the order "Paper A, Paper B, Paper C".
- Do not look only for evidence that supports the initial idea.
- Do not write "not found in this round" as "nobody has studied it".
- Do not call a place, population, or method an important gap just because it is little studied.
- Do not use abstract-level evidence to make detailed claims about samples, methods, results, or limitations.
- Do not fabricate citations, DOIs, sources, or research results.

Evidence and verification requirements:
- Provide a checkable title and a DOI or stable link for each important source.
- Label key evidence as METADATA ONLY, ABSTRACT LEVEL, FULL-TEXT LEVEL, or PRIMARY/OFFICIAL.
- When only abstracts are accessible, explicitly limit the strength of the judgement.
- Record the search date, main queries, language/time range, access failures, and coverage limitations.
- Check the full text first for recent, key, or mutually conflicting studies; when this cannot be done, mark it explicitly.

Output in the following format:
A. Research landscape summary
B. Main problem families
C. Map of theories and mechanisms
D. Core debates and competing explanations
E. Common evidence and mainstream methods
F. Relatively robust findings
G. Contradictions, null results, and reverse relationships
H. Population, context, time, and scale boundaries
I. Key-source table: source, use, evidence level, main limitations
J. Search record and parts not covered
K. Challenges to the initial research search space
L. Gate recommendation: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the field structure and the Gate are complete. Do not rewrite unresolved points as candidate research questions, and do not move on to an evidence audit or topic ranking.
```

> **Placeholder notes**: `[paste the tentative research search space from Step 1]`, `[fill in]`, `[fill in or "unsure"]`, `[fill in titles, DOIs, links, or "none"]`, `[fill in; treat it as a hypothesis to be challenged]`

---

## Step 3 — Find Unresolved Research Problems

#### Unresolved Problem Finder

- **When to use it**: Use it after the Step 2 landscape has passed, to turn contradictions, failed explanations, and measurement or timing problems into explicit knowledge uncertainty. Still do not write the final research-question wording at this point.
- **Required input**:
  - The research search space and the landscape summary;
  - Robust findings, debates, and competing explanations;
  - Measurement, time, scale, and method limitations;
  - The evidence levels and search boundaries of key sources;
  - What the student most wants to figure out.
- **Stop condition**: Stop once you have 3–7 unresolved problems that have passed the four-question test and the Step 3 Gate.
- **What to save**: Save the Unresolved Problem Cards (passed or awaiting revision), the closest prior studies and evidence levels, the reasons for elimination, the items needing human judgement, and the Step 3 Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
Based on my research landscape, identify the unresolved "research problems", but do not generate final research-question wording, titles, or a research plan.

Research search space:
[fill in]

Research landscape summary:
[fill in]

Relatively robust findings:
[fill in]

Debates, competing explanations, contradictory results, null results, or reverse relationships:
[fill in]

Measurement, method, time, or scale limitations:
[fill in]

Important boundaries:
[fill in]

Recent new evidence, sources, or changes:
[fill in or "unsure"]

What I personally most want to understand:
[fill in]

Current evidence levels and search limitations:
[fill in]

Task:
1. Identify 3–7 candidate unresolved research problems.
2. Classify each problem mainly as one of: contradictory findings, competing explanations, unclear mechanism, measurement failure, temporal process not captured, unexplained heterogeneity, scale mismatch, new evidence that makes an old question answerable, or literature integration with a scientific rationale.
3. Apply the four-question test to each candidate:
   a. What do we already know?
   b. What exactly remains unexplained or contested?
   c. Why would resolving it change existing understanding?
   d. What evidence could distinguish the possibilities?
4. Distinguish "genuine knowledge uncertainty" from "merely populations, places, periods, or methods that have been little studied".
5. Identify, for each problem, the most likely alternative explanation, the closest prior study, and the termination conditions.
6. If additional searching is needed to make a judgement, do only a bounded check, and state the evidence level and the search limitations.

Prohibited:
- Do not treat "few studies have been done" or "nobody has studied this place/population" directly as a PhD problem.
- Do not present the use of new data sources, new methods, or interdisciplinarity itself as a contribution.
- Do not automatically write a correlation as a causal mechanism.
- Do not keep weak problems just to reach the required number.
- Do not generate final research questions, hypotheses, titles, method plans, or rankings.
- Do not claim "first" or "nobody has studied it"; by default, such claims are not allowed in this round.

Evidence and verification requirements:
- Important judgements must correspond to sources in the research landscape; for supplementary sources, provide a DOI or stable link.
- Mark whether each piece of key evidence is METADATA ONLY, ABSTRACT LEVEL, FULL-TEXT LEVEL, or PRIMARY/OFFICIAL.
- If a similar study was checked only at the abstract level, lower the strength of the conclusion.
- Keep "not found" strictly separate from "confirmed not to exist".
- Retain counterevidence and evidence that may indicate the problem has already been solved.

Output in the following format:
A. Overview of candidate unresolved problems
B. A structured card for each problem:
   - Working name
   - Main type
   - What is known
   - What is unresolved or in conflict
   - Why it matters
   - Explanations that can be distinguished
   - Evidence needed
   - Closest prior studies and evidence levels
   - Whether it is genuine knowledge uncertainty or merely little studied
   - Strongest objection
   - Termination or downgrade conditions
C. Weak gaps that were eliminated, and why
D. Items that still need human judgement
E. Gate recommendation: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the unresolved research problems and the Gate are in place. Do not generate candidate research-question wording, do not choose methods, and do not rank.
```

> **Placeholder notes**: `[fill in]`, `[fill in or "unsure"]`

---

## Step 4 — Map Observable Evidence

#### Evidence Mapper — QUICK RUN

- **When to use it**: Use it to screen 2–4 evidence routes that might make the core problem observable. Move to the Deep Run only if at least one route is worth verifying.
- **Required input**:
  - One priority unresolved problem;
  - The explanations, meanings, or processes that need to be distinguished;
  - What must be observed;
  - Known sources of data or materials;
  - Boundaries on location, language, time, budget, access, ethics, and safety.
- **Stop condition**: Stop once you have 2–4 screened routes and the Quick Run Gate.
- **What to save**: Save the evidence-route summary table, each route's claim ceiling, evidence state, key unknowns, minimal verification action, and the Quick Run Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
Build a lightweight "evidence map" for the unresolved research problem below. The goal is to judge whether there are evidence routes worth verifying in depth, not to complete a comprehensive audit of data or sources.

Unresolved research problem:
[fill in]

Explanations, meanings, mechanisms, or processes that need to be distinguished:
[fill in or "unsure"]

What I think must be observed:
[fill in or "unsure"]

Sources I already know about:
[fill in or "none"]

Practical constraints:
- Location and language: [fill in]
- Time and budget: [fill in]
- Access, ethics, and safety: [fill in or "unsure"]

Task:
1. Restate in one sentence what the researcher must observe in order to advance this problem.
2. Propose 2–4 genuinely relevant evidence routes. Choose according to the problem among surveys, longitudinal data, interviews, ethnography, observation, archives, documents, media/platform corpora, digital traces, administrative records, experiments, or organizational access; there is no requirement to cover every type.
3. For each route, do a preliminary check of: construct or meaning, unit of analysis or unit of material, time, sample/corpus/setting/event/archive coverage, access, ethics, and source-generation bias.
4. State what conclusions each route can support and what conclusions it cannot support.
5. Label each source as NAMED, DOCUMENTED, ACCESS-CONFIRMED, or TESTED; do not upgrade the state without evidence.
6. For the most promising route, write one minimal verification action, and judge whether it is worth moving on to the Deep Run.

Prohibited:
- Do not default to giving priority to quantitative data, and do not forcibly recommend mixed methods merely to appear comprehensive.
- Do not treat variable names, file titles, or keywords as proof of construct validity.
- Do not fabricate sample/corpus scope, access permissions, ethics approval, or the contents of sources.
- Do not decide that a source is suitable just because it is public, large, or well known.
- Do not generate a final research question, choose a method, or run a pilot.

Evidence and verification requirements:
- For known sources, give a currently checkable official or primary link; if it cannot be verified, keep it as NAMED.
- State whether the information comes from a catalog, a questionnaire, archive documentation, an institutional page, a paper, or a student assumption.
- DOCUMENTED does not mean feasible; ACCESS-CONFIRMED must refer to the researcher's own actual conditions.
- Write unknown items as "unknown"; do not guess to fill the gaps.

Output in the following format:
A. What must be observed
B. A short table of 2–4 evidence routes
C. For each route: construct/meaning, unit/material, time, coverage, access, ethics, and source bias
D. For each route, the conclusions it can and cannot support
E. Current evidence state and key unknowns
F. One minimal verification action
G. Quick Run Gate: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the screening and the Quick Run Gate are complete. Do not verify comprehensively, and do not move on to candidate-question generation or a pilot.
```

> **Placeholder notes**: `[fill in]`, `[fill in or "unsure"]`, `[fill in or "none"]`

#### Evidence Mapper — DEEP RUN

- **When to use it**: Use it only after the Step 4 Quick Run result is PASS, to verify in depth 1–3 surviving evidence routes.
- **Required input**:
  - The unresolved problem and what must be observed;
  - The explanations or processes that need to be distinguished;
  - Unit, time, and scope;
  - The 1–3 routes kept after the Quick Run, and their states;
  - Boundaries on access, ethics, safety, language, budget, and skills.
- **Stop condition**: Stop once you have 1–3 routes verified in depth and the Step 4 Gate.
- **What to save**: Save the Evidence Map: route states, fit judgements, claim ceilings, source bias, key unknowns, verification actions, stop conditions, and the Step 4 Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
The Step 4 Quick Run has received PASS. I have chosen 1–3 evidence routes to continue with. Verify these routes in depth and draw up the evidence map. Do not generate a final research question, and do not default to giving priority to quantitative data.

Unresolved research problem:
[fill in]

What is already known:
[fill in]

Explanations, mechanisms, or processes that need to be distinguished:
[fill in]

Phenomena, experiences, meanings, relationships, events, or materials that must be observed:
[fill in]

Units, time, and scope needed:
[fill in or "unsure"]

The 1–3 source routes kept after the Quick Run:
[fill in the source, evidence type, and current state]

Practical constraints:
- Location and language: [fill in]
- Time and budget: [fill in]
- Data/organization/archive access: [fill in or "unsure"]
- Ethics, privacy, and researcher safety: [fill in or "unsure"]
- Current skills: [fill in]

Task:
1. Verify only the 1–3 evidence routes kept after the Quick Run; if you find a clear mismatch, you may propose one replacement route, but do not expand without limit.
2. For each route, check construct/meaning, unit, time, coverage, access, ethics, and missingness or source bias.
3. State which claims it can support and which it cannot.
4. Prefer official catalogs, questionnaires, codebooks, archive rules, primary materials, or the data provider's own documentation as the basis for verification.
5. Label each as NAMED, DOCUMENTED, ACCESS-CONFIRMED, or TESTED; do not write DOCUMENTED as already feasible.
6. Identify the key unknowns, the minimal verification action, and the stop condition.
7. If the evidence can be complementary, state the role of each; do not make the blanket claim that "mixed methods are more comprehensive".

Prohibited:
- Do not recommend a source with priority just because it is large, well known, or easy to download.
- Do not treat variable names, keywords, or file titles as proof of construct validity.
- Do not fabricate sample sizes, variables, archive scope, access permissions, or ethics approval.
- Do not treat a paper's having used a source as proof that I can access it too.
- Do not force interviews, ethnography, archives, or corpora into an X/Y model.
- Do not substitute methodological complexity for the fit between problem and evidence.
- Do not generate candidate research questions or choose a final project.

Evidence and verification requirements:
- For any state at DOCUMENTED or above, give a link to the official or primary source and state what was verified.
- Access, permissions, and current contents should still be confirmed from the provider's own documentation.
- Mark unverified samples, coverage, permissions, and variables as unknown.
- Record the verification date; for access conditions that can change, use current official information.
- When the key official documentation cannot be accessed, keep the state as NAMED.

Output in the following format:
A. What the problem requires us to observe
B. Overview of evidence routes
C. Route-by-route fit table: source/type, evidence state, construct or meaning, unit, time, coverage, access, ethics, source bias, claims it can and cannot support, key unknowns, minimal verification action, stop condition
D. Complementary evidence and the role of each
E. The 1–3 most realistic routes, unranked, with only the basis stated
F. Items that must be decided by the student, a human, or an institution
G. Gate recommendation: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the evidence map and the Gate are complete. Do not generate candidate questions, finalize a method, run a pilot, or rank projects.
```

> **Placeholder notes**: `[fill in]`, `[fill in or "unsure"]`, `[fill in the source, evidence type, and current state]`

---

## Step 5 — Generate Candidate Research Questions

#### Candidate RQ Generator

- **When to use it**: Use it after Step 4 has passed, to generate 6–12 candidates that can be attacked, using the three routes. Novelty, PhD feasibility, and final priority are not proven at this point.
- **Required input**:
  - The tentative research search space;
  - 1–3 priority unresolved problems with their four-question summaries;
  - Surviving evidence routes, their states, and claim ceilings;
  - Competing explanations or mechanisms;
  - Hard constraints;
  - For Mode C, the original wording of the existing question (if any).
- **Stop condition**: Stop once you have 6–12 Candidate RQ Cards and the Step 5 Gate.
- **What to save**: Save all Candidate RQ Cards, the handling of pseudo-variants, failed generation routes, assumptions/unknowns, and the Step 5 Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
Based on the research landscape, unresolved problems, and evidence map I have already completed, generate a set of candidate research questions that can be seriously criticized. For now, do only Step 5: generate. Do not make a final selection, and do not write up the generated results as if they had already passed novelty, feasibility, or PhD-scale review.

My entry mode:
[Mode A / Mode B / Mode C]

Tentative research search space:
[fill in]

The 1–3 unresolved research problems I plan to advance:
[fill in; for each problem, state what is known, what is unresolved, why it matters, and the distinguishing evidence]

Surviving evidence routes:
[fill in the sources or materials, the evidence state, and the claims they can and cannot support]

Competing explanations or mechanisms:
[fill in or "unsure"]

My hard constraints:
[fill in]

Existing tentative research question:
[fill in or "none"]

Task:
1. Check the three minimum conditions: at least one consequential unresolved problem, at least one matching evidence route, and a clear claim ceiling. If any one is missing, stop generating and give REVISE.
2. Generate, as a rule, 6–12 candidates from three routes:
   - Problem-driven: directly reduce an unresolved knowledge problem;
   - Evidence-driven: use new observational capacity to pose answerable questions afresh;
   - Mechanism-driven: compare processes or explanations and their observable traces.
3. Do not split the candidates mechanically evenly among the three routes, but include at least one meaningful candidate from each; where a route does not apply, explain why, and do not pad the numbers.
4. Merge surface variants that merely swap the place, population, data, or method. Keep at least three candidates that genuinely differ in problem, explanation, time, scale, or contribution logic.
5. Fill in a Candidate RQ Card for each candidate:
   - Candidate ID and generation route
   - The corresponding knowledge problem
   - Precise research question
   - Core concepts, meanings, or explanatory focus
   - Population, actors, context, or materials
   - Unit of analysis or unit of material
   - Time or process boundaries
   - Evidence route and current state
   - Proposed mechanism and at least one competing explanation
   - Observable distinguishing traces
   - Maximum defensible claim
   - Contribution hypothesis
   - Most likely fatal flaw
   - One item that must be verified before entering Step 6
6. For Mode C: keep the original question as a candidate under review, and also produce at least one serious rework and one strong alternative; do not assume the original wording is the best.
7. Finally, check the substantive differences among the candidates, and flag the pseudo-variants that should be merged or deleted.

Prohibited:
- Do not write a change of place, sample, data, or method, in itself, as the contribution.
- Do not use "few people have studied it" as a complete problem or as proof of novelty.
- Do not fabricate literature, variables, archive contents, access permissions, or ethics approval.
- Do not let ready-made data determine the research question.
- Do not default to giving any research method priority.
- Do not give overall scores, rank the candidates, or choose a winner.
- Do not claim that a candidate is already novel, feasible, or PhD-worthy.

Evidence and verification requirements:
- Carry over the existing evidence levels and evidence states; do not upgrade them on your own.
- If a limited search is needed to clarify the wording of a question, state whether the level is bibliographic record, abstract, full text, or primary/official.
- Mark unverified judgements as assumptions or unknowns.
- Record failed generation routes and the reasons.
- "No similar studies found" must not be written up as a novelty conclusion.

Output in the following format:
A. Input completeness check
B. The three generation routes and their logic
C. 6–12 Candidate RQ Cards
D. Check of substantive differences among candidates
E. Pseudo-variants that should be merged, rewritten, or deleted
F. Assumptions, evidence levels, failed generations, and unknowns
G. Gate recommendation: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the candidate pool and the Gate are complete. Do not run a full novelty audit, a Reviewer 2 attack, a PhD feasibility review, overall scoring, or a final shortlist.
```

> **Placeholder notes**: `[Mode A / Mode B / Mode C]`, `[fill in]`, `[fill in; for each problem, state what is known, what is unresolved, why it matters, and the distinguishing evidence]`, `[fill in or "unsure"]`, `[fill in or "none"]`

---

## Step 6 — Attack the Ideas

#### Academic Survival Triage — QUICK RUN

- **When to use it**: An optional first-pass load-reduction tool, used to find obvious serious academic flaws among the 6–12 candidates. It cannot replace the Deep Run for surviving candidates.
- **Required input**:
  - All Candidate RQ Cards;
  - The key sources already gathered in Steps 2–5, with their evidence levels;
  - Search boundaries and obvious omissions;
  - The objections the student worries about most.
- **Stop condition**: Stop once you have a preliminary academic disposition for each candidate and the Deep Run list.
- **What to save**: Save the closest prior work and evidence levels, the initial screen for serious flaws, the dispositions, the revision/verification actions, and the Quick Run Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
Run a Step 6 QUICK RUN on the Candidate RQ Cards below. The goal is to find obvious serious academic flaws and decide which candidates are worth moving on to an in-depth Reviewer 2 review; it is not to prove novelty, and it is not to choose a winner.

Candidate RQ cards:
[paste all Candidate RQ Cards]

Key sources already gathered, with their evidence levels:
[fill in]

Existing search boundaries:
- Databases or material sources: [fill in]
- Time and language range: [fill in]
- Terms already used and adjacent literatures: [fill in]
- Obvious omissions and failed searches: [fill in]

Task:
1. Check whether each card contains the knowledge problem, the precise question wording, the construct/meaning, the unit/material, time, evidence state, mechanism, claim ceiling, and contribution hypothesis. Flag anything missing; do not fill gaps with invented facts on the author's behalf.
2. For each candidate, run a bounded search for the closest prior work. Prioritize studies that address the same knowledge uncertainty or explanatory competition, rather than only studies of the same place or population.
3. State whether the closest prior work is at the bibliographic-record, abstract, or full-text level; write down the search boundaries and failed searches. Failing to find something cannot support the conclusion "never studied".
4. Screen on four decisive questions:
   - Whether the closest prior work may already have resolved the same uncertainty;
   - Whether the core construct, meaning, or materials are mismatched;
   - Whether the evidence can support the question as worded and the claim ceiling;
   - Whether the contribution depends only on an exact combination, place, sample, or method.
5. For each candidate, write the strongest objection, one hidden assumption, and a possible revision or decisive verification action.
6. Give a disposition: SURVIVE / REDESIGN / PARK / REJECT.
7. Only candidates that are SURVIVE or whose REDESIGN has been clearly completed may move on to the Deep Run. PARK requires evidence to be added first; REJECT requires sufficient grounds.

Disposition rules:
- SURVIVE: No immediately fatal academic failure was found, but the full review has not yet been completed.
- REDESIGN: The knowledge problem may be kept, but the question wording, constructs, evidence, mechanism, or claims must change.
- PARK: Key full texts, evidence verification, or expert judgement are missing.
- REJECT: Sufficient evidence shows that the same uncertainty has already been resolved, that the constructs are fundamentally mismatched, or that the contribution rests only on an exact combination.

Prohibited:
- Do not present a small number of search results as novelty.
- Do not look only for material that supports the candidates.
- Do not use abstract-level evidence directly as the basis for a decisive REJECT.
- Do not assume that causal or quantitative standards apply to all research.
- Do not use total scores, majority votes, rankings, or a winner.
- Do not assess personal living circumstances, supervisor fit, or PhD scale.

Evidence and verification requirements:
- Provide checkable sources and evidence levels for the closest prior work.
- A judgement on which a REJECT rests should, as far as possible, reach the full-text level; when it falls short, use PARK or REDESIGN.
- Preserve the uncertainty in the evidence, counterevidence, and failed searches.
- Do not upgrade evidence states or access states.

Output in the following format:
A. This round's search boundaries and evidence depth
B. Closest prior work for each candidate
C. Initial screen on the four serious-flaw questions
D. Strongest objection, hidden assumption, and revision/verification action
E. Disposition: SURVIVE / REDESIGN / PARK / REJECT
F. Candidates moving on to the Deep Run, with reasons
G. Quick Run Gate: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the initial screen for serious academic flaws is complete. Do not carry out the in-depth seven-dimension attack, do not assess PhD feasibility, and do not create a shortlist.
```

> **Placeholder notes**: `[paste all Candidate RQ Cards]`, `[fill in]`

#### Novelty Skeptic + Reviewer 2 — DEEP RUN

- **When to use it**: Use it to attack in depth the candidates that survived the Quick Run or have already been reworked. It is best run in a new conversation that took no part in the Step 5 generation.
- **Required input**:
  - The Candidate RQ Cards kept after the Quick Run;
  - Completed reworks;
  - Key sources, closest prior work, and evidence levels;
  - Search boundaries, failed searches, and obvious omissions.
- **Stop condition**: Stop once you have the Novelty Audit, the Reviewer 2 Sheet, the final academic disposition, and the Step 6 Gate.
- **What to save**: Save, for each candidate, the closest prior work, the seven-dimension attack, the strongest objection, counterevidence, hidden assumptions, claim ceiling, revision path, disposition, and the Step 6 Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
Act as an evidence-constrained academic reviewer who is willing to reject ideas, and attack in depth the Candidate RQ Cards below that passed the Step 6 Quick Run. For now, do only academic survival; do not assess personal feasibility, supervisor fit, or an execution plan for the whole PhD thesis.

Candidate RQ cards:
[paste the SURVIVE candidates from the Quick Run and the candidates whose REDESIGN is already complete]

Closest prior work, strongest objections, and items still to be verified from the Quick Run:
[fill in]

Search boundaries and failed searches:
[fill in]

Task:
1. Check whether each card is complete; flag anything missing, and do not fill gaps with invented facts on the author's behalf.
2. Complete a Novelty Audit for each candidate:
   - Use multiple sets of terminology to look for the closest prior work;
   - Prioritize checking the full texts on which the judgement rests;
   - Compare the knowledge problem, explanation, evidence logic, and contribution;
   - State the search boundaries, evidence levels, and failed searches;
   - Do not infer "never studied" from "not found".
3. Attack from seven angles separately: novelty, construct, theory, evidence, method logic, alternative explanation, and contribution.
4. For each candidate, write the single strongest reason to reject it, one hidden assumption, the most relevant counterevidence or negative case, and one rewrite or verification action that could genuinely repair it.
5. Check whether the claim exceeds the evidence. Apply the appropriate standard according to whether the task is description, explanation, meaning, process, historical reconstruction, prediction, or causation.
6. If the contribution rests only on an exact combination, methodological novelty, a change of place, or a larger sample, say so explicitly.
7. Give a disposition: SURVIVE / REDESIGN / PARK / REJECT. Do not use an overall score or a majority vote to override a critical failure.
8. Preserve review disagreements: state which candidate looks strong on one dimension but is blocked by a different hard problem.

Prohibited:
- Do not defend the candidates or soften conclusions with encouraging boilerplate.
- Do not fabricate literature, DOIs, results, variables, material scope, or access status.
- Do not treat the number of search results as proof of novelty.
- Do not treat quantitative causal identification as the only standard for all research.
- Do not automatically deem a limitation acceptable just because it is common.
- Do not make judgements about PhD scale, personal feasibility, supervision fit, or the final shortlist.
- Do not rank, give overall scores, or choose a winner.

Evidence and verification requirements:
- For each item of closest prior work, note whether it is at the bibliographic-record, abstract, or full-text level, and give a checkable source.
- Sources on which the judgement that "the same problem has already been solved" rests should, as far as possible, reach the full-text level; when they cannot be obtained, mark the judgement "to be verified" and do not REJECT directly.
- Distinguish the contribution the author claims from the reviewer's comparative judgement.
- Mark unverified information about constructs, data, and methods as an assumption or unknown.
- Record what was not found, and within which boundaries it was not found.

Output in the following format:
A. Review boundaries and evidence depth
B. A Novelty Audit for each candidate
C. A seven-dimension attack for each candidate
D. A Reviewer 2 Sheet for each candidate: closest prior work, strongest reason for rejection, counterevidence/negative case, hidden assumption, claim ceiling, revision path, decisive verification action, disposition
E. Review disagreements and unresolved items
F. Gate recommendation: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the academic survival review is complete. Do not assess personal time, funding, location, caregiving, supervisor fit, or room for PhD-level expansion, and do not create a final shortlist.
```

> **Placeholder notes**: `[paste the SURVIVE candidates from the Quick Run and the candidates whose REDESIGN is already complete]`, `[fill in]`

---

## Step 7 — Test PhD and Personal Feasibility

#### PhD Feasibility Triage — QUICK RUN

- **When to use it**: An optional first-pass load-reduction tool, used to check the hard thresholds and key dependencies first. It does not produce a full yearly plan, and it cannot replace the Deep Run for surviving candidates.
- **Required input**:
  - Candidates that survived Step 6 or have already been reworked;
  - The core knowledge problem and claim ceiling;
  - Evidence routes and their states;
  - Known access, ethics, safety, skills, time, and supervision conditions;
  - Risks or burdens the student cannot accept.
- **Stop condition**: Stop once you have the eight hard thresholds, the key verification actions, the fatal failure condition, and the Deep Run disposition.
- **What to save**: Save the hard-threshold states and their basis, the evidence and claim checks, the key unknowns, the minimal verification actions, the minimum viable study outline, the fatal failure condition, and the Quick Run Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
Run a Step 7 QUICK RUN on the academically surviving candidate below. The goal is to first check the hard thresholds for PhD and personal feasibility, and decide whether it is worth building a full Feasibility Dossier. Do not compare multiple candidates, and do not choose a winner.

Candidate research question:
[fill in]

Step 6 disposition, strongest objections, and revisions already completed:
[fill in]

Core knowledge problem, contribution hypothesis, and claim ceiling:
[fill in]

Evidence routes and states:
[fill in NAMED / DOCUMENTED / ACCESS-CONFIRMED / TESTED]

Known practical conditions:
- Access and permissions: [fill in or "unknown"]
- Ethics and researcher safety: [fill in or "unknown"]
- Current skills and required training: [fill in or "unknown"]
- Time, funding, location, and language: [fill in or "unknown"]
- Supervision and institutional resources: [fill in or "unknown"]
- Unacceptable risks or burdens: [fill in]

Task:
1. Screen the eight hard thresholds one by one: core evidence, access and permission, ethics, researcher safety, time, required skills, supervision/resources, and final scientific informativeness.
2. Mark each as CONFIRMED / RESOLVABLE DEPENDENCY / UNKNOWN / FAIL, and give the current basis. UNKNOWN must not be written as passing, and a FAIL must not be offset by other strengths.
3. Check the evidence state against the claim ceiling: DOCUMENTED does not equal confirmed access, and conclusions that the existing materials cannot support still cannot be promised.
4. For each UNKNOWN or RESOLVABLE DEPENDENCY, give one minimal verification action, the person or institution that can confirm it, and the decision date.
5. Write the candidate's minimum viable study outline: what it must at least observe, what it can answer, and what it cannot answer. Do not design a full research plan.
6. Write one fatal failure condition.
7. Give a disposition: ENTER DEEP RUN / REDESIGN / PARK / REJECT.

Prohibited:
- Do not use total scores, weighted averages, or the number of strengths to override a FAIL.
- Do not treat DOCUMENTED as ACCESS-CONFIRMED.
- Do not claim that ethics approval, permission, supervisor willingness, or funding has already been obtained.
- Do not automatically mark a method as FAIL because the student does not currently know it; check the training time and support.
- Do not treat three papers, mixed methods, or causal identification as default requirements for every PhD.
- Do not suggest a pilot that bypasses access, privacy, platform rules, or ethical restrictions.
- Do not produce a detailed 12-month plan, and do not create a shortlist or a winner.

Evidence and verification requirements:
- For access, resource, and institutional conditions that can change, use current official sources and note the date; if they cannot be verified, write UNKNOWN.
- Distinguish public rules, what I have confirmed myself, and speculation.
- Retain failed access attempts, contacts, or material checks.
- Separate personal preferences from external facts.

Output in the following format:
A. Initial screen of the eight hard thresholds
B. Evidence state and claim ceiling check
C. Key unknowns and minimal verification actions
D. Minimum viable study outline
E. Fatal failure condition
F. Disposition: ENTER DEEP RUN / REDESIGN / PARK / REJECT
G. Quick Run Gate: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the initial screen of the hard thresholds is complete. Do not build a full 12-month plan, a training plan, thesis extensions, or a final shortlist.
```

> **Placeholder notes**: `[fill in]`, `[fill in NAMED / DOCUMENTED / ACCESS-CONFIRMED / TESTED]`, `[fill in or "unknown"]`

#### Feasibility Auditor + PhD Scope Auditor — DEEP RUN

- **When to use it**: Use it only for candidates that received ENTER DEEP RUN after the Step 7 Quick Run. Use it to build a complete PhD and personal feasibility dossier.
- **Required input**:
  - The candidate question, the Step 6 result, and the Quick Run hard thresholds;
  - Evidence routes, their states, and claim ceilings;
  - Preliminary design;
  - Boundaries on access, ethics, safety, skills, time, funding, and personal life;
  - Known supervision and institutional resources;
  - The student's long-term interests and the capabilities they want to develop.
- **Stop condition**: Stop once you have the complete PhD Feasibility Dossier, the disposition, and the Step 7 Gate.
- **What to save**: Save the hard thresholds, the minimum viable study, the reality check, PhD scale, the 12-month dependencies, training/supervision needs, personal boundaries, the fatal failure condition, the disposition, and the Step 7 Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
The Step 7 Quick Run has confirmed that this candidate is worth continuing. Build a complete PhD and personal feasibility dossier for the candidate below. Do not redo a full novelty review, and do not compare candidates or choose a winner.

Candidate research question:
[fill in]

Step 6 disposition, strongest criticisms, and revisions already completed:
[fill in]

Quick Run hard thresholds, key unknowns, and verification actions:
[fill in]

Core knowledge problem, contribution hypothesis, and claim ceiling:
[fill in]

Evidence routes and states:
[fill in NAMED / DOCUMENTED / ACCESS-CONFIRMED / TESTED]

Preliminary design or analysis tasks:
[fill in or "unsure"]

Access, permissions, ethics, and safety:
[fill in the known conditions and the unknowns]

My practical circumstances:
- Current skills: [fill in]
- Time available for training: [fill in]
- Funding and travel conditions: [fill in]
- Location, language, and institutional eligibility: [fill in]
- Visa, employment, caregiving, health, or other boundaries: [fill in the parts you are willing to share]
- Risks or burdens I cannot accept: [fill in]

Supervision and institutional resources:
[fill in the known resources; write "unknown" where unknown]

My long-term interests and the capabilities I want to develop:
[fill in]

Task:
1. Update the eight hard thresholds: core evidence, access and permission, ethics, researcher safety, time, required skills, supervision/resources, and final scientific informativeness. Use CONFIRMED / RESOLVABLE DEPENDENCY / UNKNOWN / FAIL.
2. For each UNKNOWN or RESOLVABLE DEPENDENCY, write the minimal verification action, who confirms it, the evidence required, and the latest decision date. Do not treat unknowns as passes.
3. Design a minimum viable study, and state what it can and cannot answer.
4. Propose a compliant minimal reality check that tests only access, materials, recruitment, workload, or the analysis workflow, without hunting for significance and without bypassing ethics or permissions.
5. Check PhD scale: whether the first study can be launched; whether the core puzzle can be deepened coherently; whether the extension merely adds places, methods, or populations; whether the project is too small or overextended.
6. Give 2–4 development paths around the same core problem, without requiring a fixed number of papers or mixed methods.
7. Build a dependency plan for the next 12 months, specifying the sequence of dependencies, the verification evidence, the person responsible, the fallback if it fails, and the decision points.
8. List the skills and the order of training, distinguishing what must be mastered before starting, what can be learned during the PhD, and what needs long-term supervision or collaboration.
9. Describe the supervisory expertise and institutional resources required. Without current official evidence, do not claim a specific supervisor fit.
10. Update the fatal failure condition, and give a disposition: PROCEED TO COMPARISON / REDESIGN / PARK / REJECT.

Prohibited:
- Do not use total scores, weighted averages, or the number of strengths to override a FAIL.
- Do not treat DOCUMENTED as confirmed access.
- Do not claim that ethics approval, permission to use the data, supervisor willingness, or funding has already been obtained.
- Do not automatically judge "I can't do this yet" as infeasible; check the training time and support.
- Do not treat three papers, mixed methods, or causal identification as default requirements for every PhD.
- Do not mechanically add places, samples, methods, or sub-questions to manufacture PhD scale.
- Do not suggest a pilot that bypasses access, platform terms, privacy, or ethical restrictions.
- Do not rank scholarly contributions, compare candidates, or choose a winner.

Evidence and verification requirements:
- For access, resources, supervisor status, training, and institutional requirements that can change, use official sources and note the date; if they cannot be verified, write unknown.
- Distinguish public rules, conditions I have already confirmed myself, and speculation.
- List failed access attempts, contacts, trial retrievals, or material checks.
- Put personal preferences and external facts in separate columns.

Output in the following format:
A. Hard-threshold table
B. Minimum viable study and claim ceiling
C. Minimal reality check
D. PhD scale: too small / coherent / overextended
E. Possible development paths
F. 12-month dependency plan
G. Skills and training plan
H. Access, ethics, safety, and personal conditions
I. Required supervision and institutional resources
J. Fatal failure condition and fallback routes
K. Items that require confirmation by a human or an institution
L. Disposition: PROCEED TO COMPARISON / REDESIGN / PARK / REJECT
M. Gate recommendation: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the feasibility dossier for the single candidate is complete. Do not compare or rank multiple candidates, and do not create a shortlist or PhD Topic Cards.
```

> **Placeholder notes**: `[fill in]`, `[fill in NAMED / DOCUMENTED / ACCESS-CONFIRMED / TESTED]`, `[fill in or "unsure"]`, `[fill in the known conditions and the unknowns]`, `[fill in the parts you are willing to share]`, `[fill in the known resources; write "unknown" where unknown]`

---

## Step 8 — Build the Final Shortlist

#### Topic Comparator + Topic Card Builder

- **When to use it**: Use it only for directions that have passed Step 6 and Step 7. Keep at most three directions, present the trade-offs, and do not choose an automatic winner.
- **Required input**:
  - The Candidate RQ Card of each candidate;
  - The Step 6 strongest objection and disposition;
  - The Step 7 hard thresholds, disposition, and fatal failure condition;
  - The student's non-negotiable boundaries, affordable burdens, and long-term knowledge interests;
  - The current decision timeline.
- **Stop condition**: Stop once you have a shortlist of at most three directions, a score-free comparison matrix, Topic Cards, and the Step 8 Gate.
- **What to save**: Save the shortlist eligibility, the reasons for not being shortlisted, the Final Topic Comparison Matrix, a PhD Topic Card for each finalist, the decisive next step, and the Step 8 Gate.

**Copy-paste prompt (verbatim, ready to use)**

```text
Organize the directions below, which have passed the Step 6 academic survival review and the Step 7 PhD/personal feasibility review, into a final shortlist. For now, do only Step 8: shortlist and trade-off comparison. Keep at most three directions, and do not automatically choose a winner.

Candidate materials:
[paste the Candidate RQ Card, Reviewer 2 Sheet, and PhD Feasibility Dossier summary for each direction]

My non-negotiable boundaries:
[ethics, safety, location, time, funding, life circumstances, or other boundaries]

The learning and access burdens I am willing to take on:
[fill in]

The phenomenon or debate I most want to understand in the long run:
[fill in]

Timeline for applying, contacting supervisors, or making decisions:
[fill in]

Task:
1. Run the shortlist eligibility check. Only directions that received SURVIVE or completed REDESIGN in Step 6, received PROCEED TO COMPARISON in Step 7, and have no unresolved hard-threshold FAIL may enter the active shortlist.
2. Keep at most three directions. Do not add weaker candidates just to fill the numbers; when two are substantively duplicates, keep only one. Record the other directions as REDESIGN / PARK / REJECT, and do not delete the reasons.
3. Build the Final Topic Comparison Matrix, comparing the directions in short text with the basis for each judgement:
   - my intellectual attraction to it
   - importance of the knowledge problem
   - answerability and claim ceiling
   - contribution logic
   - core evidence and its state
   - biggest hard risks and unknowns
   - ethics and researcher safety
   - learning and execution burden
   - supervision and institutional resource needs
   - minimum viable study
   - room for PhD development
   - fatal failure condition
4. Do not compute item scores, total scores, weights, rankings, or win rates. Any hard-threshold failure must stay visible.
5. Distinguish which differences can be reduced by new facts or verification actions, and which are value and life trade-offs that I must bear myself.
6. Fill in an 18-field PhD Topic Card for each finalist:
   1) Working direction
   2) Research puzzle
   3) What we already know
   4) What remains unresolved
   5) Exact research question
   6) Why it matters
   7) Proposed explanation or mechanism
   8) Population, setting or materials
   9) Evidence and access status
   10) Likely method and maximum defensible claim
   11) Main contribution
   12) Biggest risk and fatal failure condition
   13) Why this is PhD-sized
   14) Minimum viable first study
   15) Possible thesis extensions
   16) Required skills and ethics
   17) Potential supervision fit
   18) Next verification action
7. For each direction, give only the single next step that would most change the decision, and state how its success or failure would change the shortlist.
8. List the questions that I must decide myself, and do not answer them for me.

Prohibited:
- Do not choose, recommend, or imply an automatic winner.
- Do not use overall scores, weighted averages, star ratings, rankings, or algorithmic priorities.
- Do not let interest, contribution, or familiarity with a method override an access, ethics, safety, or evidence FAIL.
- Do not regenerate the candidate questions or quietly rewrite them.
- Do not fabricate access, ethics, supervisor willingness, resources, funding, or student-recruiting status.
- Do not describe a PARK direction as a finalist that can be started now.
- Do not predict admission, funding, publication, or PhD success.
- Do not set a fixed order of priority among research methods.

Evidence and verification requirements:
- Carry over the evidence levels, evidence states, search boundaries, and unknowns; do not upgrade them.
- When specific supervisors, project resources, or access rules depend on current information, use official sources and note the date; if unverified, write unknown.
- For each comparative judgement, note which card or which piece of evidence it comes from.
- Retain the Reviewer 2 strongest objection and the Step 7 fatal failure condition.

Output in the following format:
A. Shortlist eligibility check
B. Active shortlist: 1–3 directions
C. Directions not shortlisted, with REDESIGN / PARK / REJECT reasons
D. Final Topic Comparison Matrix (textual judgements, no scores, no rankings)
E. Differences that can be reduced through verification
F. Value and life trade-offs that the student must bear
G. A complete PhD Topic Card for each finalist
H. One decisive next step for each direction, and the effect of success/failure
I. Items that the student, supervisor, or institution must decide
J. Gate recommendation: PASS / REVISE / STOP, with reasons

Stop condition:
Stop once the shortlist, the comparison matrix, the Topic Cards, and the next steps are complete. Do not choose a winner, and do not write a research plan, application documents, or other follow-up materials.
```

> **Placeholder notes**: `[paste the Candidate RQ Card, Reviewer 2 Sheet, and PhD Feasibility Dossier summary for each direction]`, `[ethics, safety, location, time, funding, life circumstances, or other boundaries]`, `[fill in]`
