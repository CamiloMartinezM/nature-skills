# Workflow Steps 6–8: Attack the Ideas, Assess PhD Feasibility, Build the Final Shortlist

## Contents

- [Step 6 — Attack the Ideas](#step-6--attack-the-ideas)
- [Step 7 — Can This Become a PhD?](#step-7--can-this-become-a-phd)
- [Step 8 — Build the Final Shortlist](#step-8--build-the-final-shortlist)

> **Purpose**: Provides the verbatim operating specification for Steps 6–8 — academic attack review, PhD and personal feasibility assessment, and the final shortlist comparison.
> **When to load**: Load it when candidates have already come through topic development and literature mapping (Steps 2–5) and you need to review academic survival, assess feasibility, and converge on the final candidates.

## Step 6 — Attack the Ideas

> Examine from a Reviewer 2 perspective, without defending the candidate, whether it can survive academically.

The more fluently a Step 5 candidate is written, the more it needs a review that does not defend it. Step 6 asks only one question: can this research question survive academically? It attacks novelty, constructs, theory, evidence, method logic, alternative explanations, and contribution separately. For now it does not ask whether you have time to learn the methods, whether you can relocate to the field site, whether a supervisor would be a good fit, or whether the project can grow into a full PhD thesis; those belong to Step 7.

Here Codex is not a co-author but an evidence-constrained Reviewer 2. Its job is not to seem harsh but to find, as early as possible, the reasons that would genuinely invalidate the question.

### What are you trying to achieve?

Put each Candidate RQ Card through two layers of review:

- 1. Novelty Audit: Find the closest existing studies and compare whether they have already posed and answered the same knowledge problem.
- 2. Reviewer 2 Sheet: Raise the strongest scholarly objection and state what revision or evidence could answer it.

In the end, each candidate can receive only one of four dispositions:

- SURVIVE: within the current search boundary, the strongest objection has not yet invalidated it;
- REDESIGN: the knowledge problem is worth keeping, but the question, constructs, evidence, mechanism, or claim must change;
- PARK: there is currently not enough information; wait for a key full text, source verification, or expert judgement;
- REJECT: the core scholarly rationale has failed and should not be pushed forward by polishing.

These dispositions are not scores, and they are not permanent truths. SURVIVE only means the candidate can move on to Step 7; it never means "novelty has already been proven" or "suitable for a PhD".

### Why does this matter?

Generative models are naturally good at finding reasons for content they have just generated. If you ask "which one is best" in the same conversation, the model will often carry forward the original assumptions, write tiny differences up as contributions, and use "few studies" to cover up the closest prior work.

A useful attack must guard against at least five errors:

- Exact-combination fallacy: nobody has studied this country, this group, this variable, and this method together, so the question is called novel;
- Construct drift: the question is about institutional trust, but the evidence records only satisfaction or service use;
- Theory decoration: theory names are listed, but there are no competing explanations;
- Evidence overpromising: the materials can only describe or explain meaning, but the question promises a population-level effect, causation, or a complete process;
- Circular contribution: the research matters because it fills a gap; the gap matters because there is no research yet.

The aim of the attack is not to eliminate as many candidates as possible. It should make the directions that remain more honest, send repairable problems into REDESIGN, send directions that temporarily lack evidence into PARK, and allow directions that genuinely fail to be rejected.

### What do you need to give Codex?

Number each Step 5 candidate RQ card separately and attach the most relevant evidence already found. Do not give only the topic statement.

```text
Candidate RQ Card ID:

Knowledge problem:
Precise research question:
Core concept, meaning, or explanatory focus:

Population, actors, context, or materials:
Time and unit of analysis:
Evidence route and status:
Proposed mechanism:
Competing explanations:
Claim ceiling:
Contribution hypothesis:
Possible fatal flaws:

Closest prior studies already found in Steps 2–5:
- Source:
- Evidence level: bibliographic record / abstract / full text / primary or official sources
- Relationship to this candidate:

Search boundary and obvious omissions:

Objections I am most worried about:

Unknown:
```

If there are many candidates, you can first have Codex check whether the cards are complete, then attack them in batches. Do not provide only the topic to save space; without the knowledge problem, evidence, and claim ceiling, the criticism turns into a generic "the sample may be biased".

### What should Codex do?

1. Find the closest prior work first

Codex should run limited but targeted searches using several sets of keywords for the candidate, adjacent concepts, key authors, and citation chains. The goal is to find the closest studies, not to collect supporting citations.

When comparing, ask: does the existing work address the same knowledge uncertainty, the same competition between explanations, a similar evidence logic, and the same contribution claim? A different location or sample is not enough to count automatically as a difference.

Failed searches must keep their boundaries. "Not found within this search's databases, time range, languages, and search strings" must not be rewritten as "nobody has ever studied it".

2. Attack the seven academic dimensions separately

- 1. Novelty: How much has the closest prior work already done? What difference genuinely remains?
- 2. Constructs: Are the target concept, indicators, proxies, meaning, and materials consistent?
- 3. Theory: Does the theory generate different expectations, or does it only put a label on the problem?
- 4. Evidence: Do the unit of observation, time, coverage, and source-generation process support the question as worded?
- 5. Method logic: Can the proposed analysis handle the comparison, process, or explanation the question requires?
- 6. Alternative explanations: What else could equally produce the observed results? What negative cases or traces could distinguish between them?
- 7. Contribution: What understanding would a credible answer change, rather than merely adding one more case?

These attacks must work whether the materials are quantitative, qualitative, archival, documentary, corpus-based, ethnographic, or mixed. Method criticism should start from the inferential task and must not treat causal identification as the default standard for all research.

3. Write out the strongest objection instead of listing minor flaws

The Reviewer 2 Sheet should contain one main objection that would genuinely change the candidate's fate. The format is: if this objection holds, why is the candidate no longer worth pursuing? What evidence or revision would be needed to answer it?

Minor limitations may be recorded, but ten generic weaknesses must not be used to hide the most critical failure.

4. Distinguish repairable problems from hard failures

Typical repairable problems include narrowing the question, correcting a construct, scaling back the claim, changing the comparison, or re-specifying the mechanism. Typical hard failures include: the closest prior work has already resolved the same uncertainty with comparable evidence; the core construct is incompatible with the available evidence; the question's contribution depends entirely on an exact combination; or any reasonable revision would turn the question into a different study.

5. Preserve review disagreements

If different review angles give different results, do not average them automatically. Record the dispute: for example, the novelty review finds a difference, but the construct review finds that the evidence measures the wrong thing; the candidate still needs REDESIGN or PARK and cannot pass by majority vote.

Copy-paste prompt

Short preview: When there are many candidates, first use QUICK RUN for an initial screen of the closest prior work and serious flaws; hand only SURVIVE candidates, or candidates that have been reworked, to DEEP RUN, which attacks novelty, constructs, theory, evidence, method logic, alternative explanations, and contribution separately.

Full copy-paste version: Prompt Library — Academic Survival Triage / Novelty Skeptic + Reviewer 2

### What should the output look like?

Mini example: "public participation" in planning documents

HYPOTHETICAL TEACHING EXAMPLE — NOT A VERIFIED TOPIC

The following is a hypothetical review excerpt; it does not represent actual literature search results.

Candidate summary

How did a city's planning documents from 1970–2000 redefine "public participation", and did these changes in definition alter which actors were recognized as a public entitled to speak?

Novelty Audit excerpt

Closest prior work: unknown. So far there is only abstract-level research on the history of urban planning, and it has not been confirmed whether it analyzes the same city, the same institutional categories, and the same knowledge problem.

Conclusion that cannot be drawn: The candidate cannot be called novel merely because no exact case for this city has been found yet.

Next step: Obtain the full texts of the two closest studies and compare whether they have already traced participant categories and formal decision-making power.

Reviewer 2 Sheet excerpt

Strongest reason for rejection: Changes in the language of the documents may merely reflect changes in administrative writing conventions and cannot show that the institutional roles of actual participants changed.

Hidden assumptions: The categories in formal texts can represent the speaking positions that the institution permits.

Negative case: The documents add the wording of "participation", but the speakers and decision-making power in the meeting minutes do not change.

Claim ceiling: The study can analyze the formal categories on record and how they change; it cannot infer residents' actual influence from the documents alone.

Revision path: Restrict the question to how the formal categories change; if institutional roles are to be discussed, add meeting records or other materials in which participants' positions can be observed.

Disposition: REDESIGN

This result did not declare SURVIVE just because the archive can be downloaded, and it did not require archival research to prove causal effects. What it attacks is whether the materials can support the claim about institutional change in the question.

Blank reusable template

```text
Novelty Audit

Candidate ID:
Search boundary:
Closest prior work 1:
Evidence level: bibliographic record / abstract / full text
What it has already answered:
What it has not answered:
Substantive difference from this candidate:
Whether the difference changes the knowledge judgement:

Closest prior work 2:
[repeat the fields above]

Failed searches and obvious omissions:
What can currently be said:
What cannot currently be said:

Reviewer 2 Sheet

Candidate ID:
Novelty attack:
Construct attack:
Theory attack:
Evidence attack:
Method-logic attack:
Alternative-explanation attack:
Contribution attack:

Strongest reason for rejection:
If it holds, why it is fatal:
Most relevant counterevidence or negative case:
Hidden assumptions:
Claim ceiling:
Feasible revision path:
Decisive verification action:

Disposition: SURVIVE / REDESIGN / PARK / REJECT
Rationale:
```

### How do you judge whether the result is good?

- [ ] 69. Has the closest prior work actually been searched for, rather than only general literature that supports the candidate?
- [ ] 70. Are the key novelty judgements based on a sufficient evidence level, with the search boundary clearly stated?
- [ ] 71. Are the seven attacks specific to this candidate, rather than a copied generic list of limitations?
- [ ] 72. If the strongest objection held, would it genuinely change the candidate's fate?
- [ ] 73. Do the constructs, evidence, and claim ceiling fit the project's research tradition, rather than defaulting to one methodological standard?
- [ ] 74. Does REDESIGN give a revision that can change the question, rather than merely "add more data"?
- [ ] 75. Is PARK tied to one specific piece of missing evidence, rather than an escape from a difficult judgement?
- [ ] 76. Has no total score, average score, or majority vote been used to override a hard failure?

Red flags

- "The search returned few results, so it is highly original."
- Leaving the closest prior work at the bibliographic-record or abstract level while directly asserting that the candidate has already been done or has never been done.
- Searching only for studies of the same location and the same population, not for the same knowledge problem or adjacent terms.
- Writing "sample size, bias, generalizability" in all seven review columns.
- Asking only whether qualitative, archival, or interpretive research can identify causal effects.
- Ignoring construct mismatch in quantitative research just because the sample is large or the model is complex.
- The theory section lists several names but gives no differing expectations or observable traces.
- The revision path is merely "add more variables", "use mixed methods", or "enlarge the sample".
- One fatal evidence problem is averaged away by the strengths scored on the other six dimensions.
- Reviewer 2 ends up choosing the "best candidate" for the student.

### Status / Gate

Gate

PASS

At least one candidate is still SURVIVE after the closest-prior-work, construct, theory, evidence, method-logic, alternative-explanation, and contribution attacks; key sources and the search boundary are transparent; no hard failure has been averaged away.

Next step: Carry only the SURVIVE candidates, and the REDESIGN candidates whose specific revisions have been completed, into Step 7. Keep all rejection and parking reasons.

REVISE

The candidate's core knowledge problem is still worth keeping, but the question, constructs, evidence, mechanism, or claim needs to change; or the most critical closest prior work has not yet reached a sufficient evidence level.

Next step: Complete the revisions or verification specified in the Reviewer 2 Sheet, then re-run the corresponding attacks. Do not move directly to the personal feasibility comparison.

STOP

Every candidate has been defeated by closest prior work, construct mismatch, evidence mismatch, or an empty contribution, and revising them would turn them into entirely different projects.

Next step: Save the rejection ledger and go back to Step 5 to regenerate; if the failure comes from the unresolved problem or the evidence route itself, go back to Step 3 or Step 4.

Worksheets: Worksheet Appendix — Novelty Audit + Reviewer 2 Sheet

After the Gate: update Current Research State, then use the Step 6 → Step 7 handoff.

### Handoff

- **Carry forward**: SURVIVE candidates and REDESIGN candidates whose specific revisions have been completed, together with their complete candidate RQ cards, closest prior work, search boundaries, and all rejection/parking reasons.
- **Leave behind**: Candidates marked REJECT (keep the rejection ledger); candidates marked PARK (keep the parking reasons; they may be restarted once the key evidence is obtained).
- **Human decision**:
  - Whether the difference between the closest prior work and the candidate has real knowledge consequences in your discipline;
  - Which criticisms are merely limitations that can be managed, and which ones destroy the core question;
  - Whether you are willing to scale back the claim, change the concept, or give up a favored wording;
  - Whether a PARK direction is worth the time needed to obtain the key evidence;
  - Which supervisor, methods instructor, librarian, or field researcher to consult about review disagreements;
  - Which SURVIVE directions, or directions that have been through REDESIGN, are worth taking into Step 7.

  Codex can simulate objections, but it cannot represent a whole discipline, and it cannot prove novelty. Domain experts' judgement of the closest prior work still matters.
- **Blocking unknown**: PARK items where whether the closest prior work addresses the same knowledge uncertainty still awaits confirmation by a key full text, source verification, or expert judgement; points of dispute where the construct review and the novelty review conflict.

## Step 7 — Can This Become a PhD?

> Assess PhD-level feasibility and personal feasibility separately, and build a minimal research route that can realistically be started.

A research question can survive academically and still be unsuitable for development into a PhD project. It may be only the size of a single paper, or so large that it would need a team; it may depend on access that cannot be confirmed, on unacceptable ethical risk, on methods that cannot be learned within a few years, or on a combination of supervisors that does not exist in reality.

Step 7 puts two judgements side by side but does not conflate them:

- PhD-level feasibility: Can the core question support a coherent research project with room to develop?
- Personal feasibility: Can you honestly start and advance it within your own time, funding, location, skills, identity, health, and living conditions?

This step no longer attacks the candidate's novelty and contribution logic, which should already have been handled in Step 6; nor does it compare which candidate is more worth choosing, which belongs to Step 8.

### What are you trying to achieve?

Build a PhD Feasibility Dossier for each academically surviving candidate, containing at least:

- the hard-threshold results;
- one minimal study that can be started within a realistic time;
- the dependencies over the next 12 months;
- the routes for access, ethics, safety, and permission;
- the plan for methods and skills training;
- the supervision and institutional resources required;
- the path from the first study to a coherent PhD thesis;
- the conditions most likely to cause the project to fail;
- which judgements still need to be confirmed by a human or an institution.

Feasibility is not a total score. Unresolved critical access cannot be averaged away with "high interest" and "strong contribution"; unacceptable researcher safety cannot be offset by extra points for an easy method.

### Why does this matter?

In PhD applications, "feasible" often means only a vague promise: "The data can be obtained, and the method is appropriate." A real project, however, is made up of dependencies.

For example:

- an interview study first needs a workable recruitment entry point, risk management, and ethics approval;
- an archival project must confirm which materials are open, where they can be accessed, copying restrictions, languages, and the volume of materials;
- a restricted-data project may need institutional eligibility, training, approval, and a secure environment;
- an organizational study may depend entirely on a gatekeeper who has not yet agreed;
- a digital-platform study may be constrained by terms of service, privacy, and post-deletion mechanisms even when scraping is technically possible.

Another common error is to equate "being able to do one study" directly with "being able to write a PhD thesis". A workable analysis may be too narrow and answer only one descriptive question; conversely, a topic may contain three countries, four kinds of material, and five methods, and in practice be the plan of a research center.

Step 7 asks you to find the middle ground: the first study is small enough to begin, while the core puzzle is extensible enough that later studies are not arbitrarily stitched together.

### What do you need to give Codex?

Fill this in separately for each candidate. For personal circumstances you are unsure about, write "unsure"; do not let Codex guess for you.

```text
Candidate ID and research question:

Step 6 disposition and the main criticisms that still stand:

Core knowledge problem and contribution hypothesis:

Evidence route and status:
- NAMED / DOCUMENTED / ACCESS-CONFIRMED / TESTED

Preliminary research design or analysis task:
[you may write "unsure"]

Access, permission, and ethics conditions:

My current skills and methods experience:

Skills I may need to learn:

The time, funding, and location conditions I can commit:

Language, visa, caregiving, employment, health, or other practical constraints:
[write "none" if not applicable; include only what you are willing to use for this judgement]

Researcher safety, emotional burden, or identity position:

Possible supervision and institutional resources:
[it is enough to know what is needed; you do not need a supervisor's name first]

The abilities and long-term interests I want to develop during the PhD:

Still unknown:
```

You do not need to hand private information to Codex. You can abstract the constraints into statements such as "can be away at most two months a year", "cannot depend on long-term unpaid fieldwork", or "needs a fallback route that can be completed remotely". What matters is that the plan accepts real boundaries.

### What should Codex do?

1. Run the hard thresholds first, then discuss strengths

Check at least the following hard thresholds:

```text
Hard threshold | Question to ask
Core evidence | Can at least one evidence route observe the core question, rather than a convenience proxy?
Access and permission | Has access been confirmed, or is there a realistic, verifiable route to obtaining it?
Ethics | Can the risks realistically be managed in compliance with ethics requirements, rather than assuming approval will come later?
Researcher safety | Are the physical, digital, legal, political, and emotional risks acceptable?
Time | Can the decisive dependencies be answered at the application stage or early in the PhD?
Required skills | Can the missing skills be learned, or support for them obtained, within the required time?
Supervision and resources | Does the project depend on a combination of expertise or facilities that is hard to obtain together?
Scientific informativeness | Even if the study is executed successfully, can the design still answer the core question?
```

Mark each one as CONFIRMED, RESOLVABLE DEPENDENCY, UNKNOWN, or FAIL. UNKNOWN must not be treated as a pass; FAIL must not be hidden by an average score.

2. Distinguish a single study, a coherent PhD, and an overextended project

Codex should check three levels:

- Minimum viable study: Can the smallest scope produce a credible result that is relevant to the core question?
- PhD development path: Can later studies deepen the same puzzle, make comparisons, extend the evidence, or test explanations?
- Overextension alert: Does the expansion require too many sites, materials, skills, permissions, or unrelated sub-questions?

PhD scale does not mean there must be three studies, nor that mixed methods must be used. A monograph-style historical study, a long-term ethnography, a compilation of papers, and a computational project will each have a different structure. What is needed is a coherent logic of development, not a uniform format.

3. Build a 12-month dependency map

A plan is not about filling twelve months with tasks; it is about finding out what must happen first. For example, a recruitment test depends on an ethics consultation; a trial data retrieval depends on approval; archival sampling depends on the catalog and the copying rules; the timing of methods training depends on the first analysis task.

For each dependency, write down: the person responsible, the earliest verification action, the evidence required, the fallback route if it fails, and the decision date.

4. Design a minimal reality check

Where permitted, propose a reality check that does not pretend to complete the formal study: look at the real codebook and a few fields, test the archive catalog and a small batch of materials, confirm the process with the gatekeeper, assess recruitment channels, or rehearse the analysis workflow on a non-sensitive sample.

A minimal reality check is not for hunting for significant results, and it cannot bypass ethics, permission, privacy, or platform rules. It only tests whether the dependencies are real, whether the materials exist, and whether the workload can be estimated.

5. Treat personal circumstances as design boundaries

Codex can help compare training burden, travel requirements, emotional risk, and time dependencies, but it cannot judge what a student "should bear". Interests, living arrangements, identity risks, and career goals are not soft footnotes; they determine whether this is your PhD project.

6. Describe supervision needs without inventing supervisor fit

First write down which supervisory capabilities and institutional resources are needed, for example a theoretical field, archival languages, statistical design, fieldwork ethics, a secure data environment, or regional experience. Unless verified against current official sources, do not claim that a particular supervisor is willing to supervise, is recruiting students, or fits the project.

Copy-paste prompt

Short preview: First use QUICK RUN to check core evidence, access, ethics, safety, time, skills, supervision resources, and scientific informativeness. Once there is no unresolved FAIL and the key UNKNOWN items have realistic verification routes, use DEEP RUN to build the full feasibility dossier and the 12-month dependency plan.

Full copy-paste version: Prompt Library — PhD Feasibility Triage / Feasibility Auditor + PhD Scope Auditor

### What should the output look like?

Mini example: a project that requires long-term entry into an organization

HYPOTHETICAL TEACHING EXAMPLE — NOT A VERIFIED TOPIC

The following is a hypothetical feasibility demonstration; it does not mean that any institution, ethics committee, or project has already agreed to grant access.

Candidate summary

Study how informal help-seeking interactions inside an organization affect whether newly hired employees disclose difficulties at work.

Hard-threshold excerpt

```text
Hard threshold | Status | Basis | Next action
Core evidence | RESOLVABLE DEPENDENCY | Need to observe interactions or obtain accounts close to the interactions; policy documents alone are not enough | Compare what limited observation and retrospective interviews can each answer
Organizational access | UNKNOWN | No gatekeeper has agreed yet | Confirm one realistic entry point before the decision date that has been set
Ethics and confidentiality | UNKNOWN | May involve employment vulnerability and information that makes colleagues identifiable | Discuss recruitment, anonymization, and withdrawal mechanisms with ethics staff
Researcher safety | RESOLVABLE DEPENDENCY | Role conflict and organizational pressure require boundaries | Write out an exit plan and a data-protection plan
Time | UNKNOWN | The waiting time for entering the organization cannot be estimated | Set a three-month checkpoint for access verification
```

Minimum viable study

First, in one organization with clear access conditions, carry out limited interviews and document analysis around one help-seeking process, in order to understand how participants recognize the risks of disclosure. It cannot represent all new employees, nor can it observe all interactions that are never narrated.

Fatal failure condition

If, before the decision checkpoint, there is no lawful and safe route for recruiting participants, and the alternative materials cannot observe the process of judging whether to disclose, stop that design instead of passing off policy documents as actual interaction.

Disposition: PARK

The academic question has not been negated in this step, but neither organizational access nor the ethics route has been confirmed, so for now it cannot enter the final comparison as a "direction that can be started".

Blank reusable template

```text
PhD Feasibility Dossier

Candidate ID:
Research question:

Hard thresholds:
1. Core evidence: CONFIRMED / RESOLVABLE DEPENDENCY / UNKNOWN / FAIL
2. Access and permission:
3. Ethics:
4. Researcher safety:
5. Time:
6. Required skills:
7. Supervision and resources:
8. Scientific informativeness:

Basis and verification action for each item:

Minimum viable study:
Can answer:
Cannot answer:

Minimal reality check:
Prerequisite permissions:
Success signal:
Stop signal:

PhD scale: too small / coherent / overextended
Rationale:
Development path:

12-month dependency plan:
Dependency / sequence / person responsible / evidence required / decision date / fallback if it fails

Skills and training plan:
Must master before starting:
Can be learned during the PhD:
Needs supervision or collaboration:

Required supervision and institutional resources:

Personal boundaries and unacceptable burdens:

Fatal failure condition:
Alternative route:

Needs confirmation from a human or institution:

Disposition: PROCEED TO COMPARISON / REDESIGN / PARK / REJECT
```

### How do you judge whether the result is good?

- [ ] 77. Were all the hard thresholds checked separately, before the project's strengths were discussed?
- [ ] 78. Has UNKNOWN been kept as unknown, and has FAIL not been offset by a total score or other strengths?
- [ ] 79. Does the minimal study genuinely advance the core knowledge problem, rather than merely being easy to carry out?
- [ ] 80. Does the PhD development path revolve around the same puzzle, rather than mechanically adding sites, methods, or samples?
- [ ] 81. Does the 12-month plan show dependency order, persons responsible, evidence, and fallbacks if things fail, rather than an ordinary to-do list?
- [ ] 82. Does the minimal reality check comply with ethics and permissions, and does it avoid hunting for significant results?
- [ ] 83. Has the skills gap been turned into a realistic training plan, rather than automatic optimism or automatic rejection?
- [ ] 84. Do supervision, personal burden, and researcher safety genuinely affect the disposition?

Red flags

- "The data can be applied for, so access is not a problem."
- "Ethics approval can wait until later."
- Access to an organization, archive, or participants depends entirely on a gatekeeper who has not yet been contacted.
- Demonstrating "PhD scale" by adding three countries, four kinds of material, and multiple methods.
- Packaging a single descriptive analysis as a complete PhD development path.
- Writing the student's current lack of a method directly as a hard failure, or conversely assuming it can be mastered in a few weeks.
- The goal of the pilot is "to first see whether there are significant results".
- Ignoring the researcher's identity, legal risk, digital security, or emotional burden.
- Inventing a specific supervisor's willingness, recruiting status, or institutional resources.
- An access or ethics FAIL is offset by high scores for interest, contribution, or skills.

### Status / Gate

Gate

PASS

There is no unresolved hard-threshold FAIL; every key UNKNOWN has a realistic verification route and a decision date; the minimal study can be started within a reasonable time; the core puzzle has room for coherent PhD development; personal and supervision boundaries have been built into the design.

Next step: Carry the candidates whose disposition is PROCEED TO COMPARISON, together with their complete dossiers, into Step 8. Keep the dependencies and risks; do not collapse them into a single score during the comparison.

REVISE

The project may be viable, but its scope, access route, skill sequence, ethics design, timetable, or thesis development logic needs to be reworked; or a key unknown has not yet received minimal verification.

Next step: Complete one decisive verification or narrow the project, then re-check the hard thresholds. If necessary, go back to Step 4 to adjust the evidence, or go back to Step 5 to rewrite the question.

STOP

Core access, ethics, safety, time, skills, supervision, or scientific informativeness has an unmanageable FAIL; or the project, however it is scaled, is only an analysis that is too small or a research plan that is overextended.

Next step: Record the fatal failure condition. Reject or park the candidate and return to the other academically surviving directions. Do not let sunk personal investment force the project to continue.

Worksheet: Worksheet Appendix — PhD Feasibility Check

After the Gate: update Current Research State, then use the Step 7 → Step 8 handoff.

### Handoff

- **Carry forward**: Candidates whose disposition is PROCEED TO COMPARISON, together with their complete PhD Feasibility Dossiers (including the hard-threshold results, the 12-month dependency plan, the minimum viable study, the fatal failure condition, and the items to be confirmed by a human or an institution).
- **Leave behind**: Candidates marked REDESIGN (to be rechecked after a decisive verification or after the project is narrowed), PARK (access/ethics route not confirmed), or REJECT (fatal failure condition recorded).
- **Human decision**:
  - Whether this is a knowledge problem you are willing to carry for the long term, and not merely a study that can be executed;
  - Which personal, family, financial, health, and geographic boundaries cannot be compromised;
  - What you are willing to learn, and how long you are willing to spend learning it;
  - Which ethical, identity, safety, and emotional risks are unacceptable;
  - Whether the minimal version of the project still seems worth doing to you;
  - Which form of PhD development fits your disciplinary tradition and training environment;
  - When a supervisor, ethics staff member, archivist, data provider, methods instructor, or organizational contact must give real confirmation.

  Codex can make dependencies explicit; it cannot approve access, ethics, or supervisory relationships, and it cannot promise years of life arrangements on your behalf.
- **Blocking unknown**: Dependencies such as core evidence, organizational/archival access, ethics and confidentiality, researcher safety, and time that are marked UNKNOWN and have no decision date yet; these cannot enter Step 8 as a finalist.

## Step 8 — Build the Final Shortlist

> Keep no more than three directions worth discussing, and write out the trade-offs among them that cannot be eliminated.

By this point, the candidates in your hands have been through four different tests: they come from genuine knowledge problems, they can be connected to observable evidence, they have withstood academic attack, and they have a realistic route to PhD development.

Step 8 no longer generates new questions, no longer redoes Reviewer 2, and no longer announces a "best topic" with a single total score. It does only two things: keep no more than three directions worth serious discussion, and write out clearly the trade-offs among them that cannot be eliminated.

The shortlist is a decision tool, not the decision itself.

### What are you trying to achieve?

Build a final materials package containing at most three directions:

- 1. Final Topic Comparison Matrix: compare intellectual attraction, importance, answerability, contribution, evidence, risk, learning burden, supervision needs, and room for PhD development using readable judgements;
- 2. PhD Topic Card: keep one complete card for each direction, containing only the decisive information;
- 3. Next Verification Action: for each direction, identify the one next step most likely to change the decision, such as supervisor feedback, access confirmation, a small reality check, or a targeted full-text check.

The matrix does not calculate a total score. One direction may be stronger in intellectual attraction and more fragile in access; another can be started immediately but requires you to accept a narrower claim. These are not noise waiting for an algorithm to remove; they are the trade-offs you actually have to make.

### Why does this matter?

Scoring tables look objective but often hide three kinds of problems.

First, scores turn non-interchangeable conditions into interchangeable ones. A failure of access cannot be offset by a high score for theoretical interest; unacceptable ethical risk cannot be made up for by familiarity with the method.

Second, weights are themselves judgements. Setting "novelty" at 25% and "personal interest" at 10% does not remove subjectivity; it only hides it inside a formula.

Third, a single ranking creates false certainty. Candidates often depend on different unknowns: one needs confirmation of how much of the archive is open, one needs participant recruitment tested, and another needs a judgement on whether the claim is still important enough. The most useful action at this point is not to announce a champion but to find which new evidence would most change the choice.

The final shortlist must also guard against "survivor amnesia". If Step 6 found construct risk and Step 7 found access dependencies, these must not disappear from a polished Topic Card.

### What do you need to give Codex?

Input only candidates that have passed Step 7. PARK items may be kept in a side note, but they must not be packaged as finalists that can be started now; a direction with an unresolved hard-threshold FAIL must not enter the shortlist.

```text
Candidate direction 1:
- Candidate RQ Card:
- Step 6 strongest objection and disposition:
- Step 7 hard thresholds and disposition:
- Maximum defensible claim:
- Fatal failure condition:
- Next piece of evidence that could change the decision:

Candidate direction 2:
[repeat the fields above]

Candidate direction 3:
[fill in as needed; do not add one just to reach three]

My comparison boundaries:
- The question I most want to understand over the long term:
- Ethical, life, or risk boundaries I cannot accept:
- The learning burden I am willing to take on:
- Application or decision timing:
- Matters to confirm with a supervisor or institution:

Directions still in PARK:
[optional; record only, do not include in the current shortlist]
```

If only one direction passes, it is fine to make just one Topic Card. Do not manufacture two weak candidates to make the comparison look complete. If four or more pass, first remove substantive duplicates, then have the student choose which three are worth serious discussion.

### What should Codex do?

1. Check shortlist eligibility first

Codex should confirm that each direction:

- is at least SURVIVE in Step 6, or has completed the designated REDESIGN;
- is PROCEED TO COMPARISON in Step 7;
- has no unresolved hard-threshold FAIL;
- still shows its evidence state, claim ceiling, and fatal failure condition.

Directions that do not meet the conditions should be moved to the PARK, REDESIGN, or REJECT records; the thresholds must not be relaxed because there are too few candidates.

2. Compare the trade-offs in words

The cells in the matrix should state a judgement and its basis, for example:

- "The question is highly attractive, but how much of the most critical archival series is open is still unknown";
- "Can be started with confirmed materials; the claim ceiling is narrow";
- "Needs two kinds of training that can be completed in the first year; does not depend on rare facilities".

Do not convert these into 1–5 scores, and do not produce weighted total scores, star ratings, or automatic rankings.

3. Keep the hard thresholds and unknowns

Display the hard thresholds separately. Every UNKNOWN must be tied to a verification action and a decision date. If it will determine whether a direction survives, put it in the Topic Card's biggest risk and next step rather than hiding it in a footnote.

4. Identify the decisive trade-offs

Codex should point out two kinds of differences:

- differences that new evidence can reduce: whether access can be obtained, whether the materials are sufficient, whether the training time is realistic;
- value trade-offs that the student must bear: which scholarly conversation they prefer, how narrow a claim they are willing to accept, and how they are willing to live and study.

The former produces next verification actions; the latter must be left to the student.

5. Build a complete but concise Topic Card

Each card uses the 18 fields prescribed by the framework. Technical variable IDs, full search logs, file inventories, and back-end structure should not be copied in; but the key evidence levels, access status, unknowns, and failure conditions must be kept.

6. Do not give a final answer

Codex can explain "if you value A more, what the trade-off of Direction 1 is; if you cannot accept B, what happens to Direction 2". It cannot announce which direction is "best for you", and it cannot predict admission, funding, publication, or thesis success.

Copy-paste prompt

Short preview: Input only directions that have passed Step 6 and Step 7; require Codex to check shortlist eligibility first, then compare no more than three directions in words, keeping hard failures, unknowns, and fatal failure conditions. Prohibit total scores, weights, rankings, and an automatic winner.

Full copy-paste version: Prompt Library — Topic Comparator + Topic Card Builder

### What should the output look like?

Mini example: the real trade-offs between two directions

HYPOTHETICAL TEACHING EXAMPLE — NOT A VERIFIED TOPIC

The following shows only the comparison format. Both directions are hypothetical extensions of the earlier teaching examples and do not mean that they have passed real literature, access, or ethics review.

```text
Comparison item | Direction A: disclosure judgements in help-seeking interactions | Direction B: participation categories in planning documents
Intellectual attraction | The student wants to understand institutional interactions in vulnerable situations over the long term | The student is also interested, but leans more toward institutional language than on-site interaction
Answerability | Interviews can explain how interviewees reach their judgements; population proportions cannot be estimated | Documents can show changes in formal categories; they cannot represent actual participation experience
Core evidence | The recruitment and ethics routes still need real confirmation | The archive catalog describes some series; how completely they are open is still unknown
Biggest risk | Hard to reach people who did not disclose or never sought help | Surviving texts may pass off changes in administrative language as changes in institutional practice
Learning burden | Needs training in sensitive interviewing, reflexivity, and secure data handling | Needs archival languages, materials sampling, and judgement of historical context
PhD development | Can deepen around different interaction points and institutional conditions | Can deepen around change across periods, document types, and participant categories
Decisive next step | Verify a safe route with ethics staff and potential recruitment entry points | Obtain a sample of the archive catalog and check the key series and the copying rules
```

This matrix does not say that A or B is better. It shows that A is closer to the student's long-term interest but depends more on safe recruitment; B's materials boundary may be verified more quickly, but its claim must stay within the formal record.

PhD Topic Card abbreviated example

```text
Working direction: Disclosing difficulties in help-seeking interactions
Research puzzle: Formal support exists, yet it still cannot explain when students judge disclosure to be safe or useful.
What remains unresolved: How interactional cues, institutional trust, and eligibility judgements together shape the decision to disclose.
Exact research question: [keep the original wording that has already passed Steps 6–7; do not rewrite it in this step]
Evidence and access status: The interview route still needs access confirmation; the ethics design awaits verification by a human.
Maximum defensible claim: Can explain how interviewees form their judgements; cannot estimate population proportions.
Biggest risk: Recruitment covers only people who have already made contact with support.
Fatal failure condition: No lawful, safe recruitment route that can reach the key contrasting cases can be established.
Next verification action: Before the decision date, verify the plan with ethics staff and two realistic recruitment entry points.
```

Blank reusable template

```text
Final Topic Comparison Matrix

Comparison item | Direction 1 | Direction 2 | Direction 3
My intellectual attraction to it |
Importance of the knowledge problem |
Answerability and claim ceiling |
Contribution logic |
Core evidence and its state |
Biggest hard risk and unknowns |
Ethics and researcher safety |
Learning and execution burden |
Supervision and resource needs |
Minimum viable study |
Room for PhD development |
Fatal failure condition |
One decisive next step |

Do not add total scores, weights, rankings, or a winner.

PhD Topic Card

1. Working direction:
2. Research puzzle:
3. What we already know:
4. What remains unresolved:
5. Exact research question:
6. Why it matters:
7. Proposed explanation or mechanism:
8. Population, setting or materials:
9. Evidence and access status:
10. Likely method and maximum defensible claim:
11. Main contribution:
12. Biggest risk and fatal failure condition:
13. Why this is PhD-sized:
14. Minimum viable first study:
15. Possible thesis extensions:
16. Required skills and ethics:
17. Potential supervision fit:
18. Next verification action:

Still to be decided by the student:
Still needs confirmation from a human or institution:
```

The idea changed here

The correct outcome of the frozen housing walkthrough is REVISE. It did not enter candidate generation and did not produce a new housing research question. This stop result itself shows that a shortlist cannot be padded out with one familiar case, and that REVISE cannot be packaged as a finalist.

### How do you judge whether the result is good?

- [ ] 88. Does the active shortlist contain no more than three directions, with no weak candidate added just to pad the count?
- [ ] 89. Has every direction already passed Step 6 and Step 7, rather than having the missing reviews made up in this step?
- [ ] 90. Does the comparison matrix express trade-offs through judgements and their basis, with no scores, weights, rankings, or winner?
- [ ] 91. Are the hard thresholds, evidence states, biggest risks, and fatal failure conditions still visible?
- [ ] 92. Is the 18-field Topic Card complete, without stuffing in technical metadata that does not affect the decision?
- [ ] 93. Does each direction have only one truly decisive next step, with an explanation of what success or failure would change?
- [ ] 94. Is the distinction kept between unknowns that new evidence can reduce and value trade-offs that the student must bear?
- [ ] 95. Did Codex stop at the comparison materials, without making the final choice for the student or predicting success?

Red flags

- Producing a champion with a "composite score of 87/100".
- A direction fails on access or ethics but is kept because it scores higher on contribution, interest, or method.
- The three finalists are location or method variants of the same question.
- The Topic Card deletes Reviewer 2's strongest objection and keeps only the strengths.
- Rewriting DOCUMENTED or UNKNOWN as "feasible data already in hand".
- Each direction lists ten next steps, so it is impossible to see which would most change the decision.
- Forcing inapplicable content into the same kind of method indicator just to make the matrix look tidy.
- Recommending a specific supervisor without current official sources or the student's own confirmation from direct contact.
- Treating the shortlist as an admission probability or a funding prediction.
- Codex uses "taken together" to announce the final choice for the student.

### Status / Gate

Gate

PASS

The shortlist contains one to three substantively different directions with no unresolved hard failures; every Topic Card is complete; trade-offs, unknowns, and next steps are clear; the student can explain why each direction is worth serious discussion and what evidence would change the choice.

Next step: Stop this round of idea discovery. Take the cards into the supervisor conversation, or carry out one decisive verification for each direction. Do not let Codex automatically pick a champion.

REVISE

The comparison fields still contain decisive unknowns; the directions are surface variants; a Topic Card hides risks; or a direction has not really completed Step 6 or Step 7.

Next step: Go back to the relevant section to complete the missing review, or carry out one decisive verification action. Update only the fields affected by new evidence, then come back to the comparison.

STOP

No direction meets the shortlist eligibility conditions, or every direction has an unresolved hard failure in academic merit, evidence, access, ethics, safety, or PhD scale.

Next step: Do not force a proposal into being. Return to the strongest earlier unresolved problem and keep the rejection and parking records already completed; you may also wait for supervision or access conditions to change.

Worksheets: Worksheet Appendix — Final Topic Comparison Matrix + PhD Topic Card

After the Gate: update Current Research State, then use the Step 8 → supervisor/application handoff.

### Handoff

- **Carry forward**: The final materials package for one to three directions — the Final Topic Comparison Matrix, each complete PhD Topic Card (18 fields), and the Next Verification Action for each direction; plus the hard thresholds, evidence states, biggest risks, and fatal failure conditions, which must stay visible.
- **Leave behind**: Surface-variant directions (classified as REVISE); directions that have not yet completed the Step 6/7 reviews (sent back to the corresponding section); all outstanding rejection and parking records.
- **Human decision**:
  - Which knowledge problem you are still willing to keep asking about over the long term;
  - What kind of claim ceiling you are willing to accept, and what kind of contribution would be enough;
  - Which methods training, access waiting, and life arrangements you are willing to take on;
  - Which risks you are unwilling to accept even if they can be managed;
  - Which trade-offs need a potential supervisor's disciplinary judgement;
  - After the next piece of decisive evidence is obtained, whether to choose one direction, keep several directions, or go back to an earlier step.

  Codex can make the choice clearer, but it cannot own the project for you. The final choice can come after supervisor discussions, access confirmation, or a minimal reality check; it does not have to be forced to completion in this chapter.
- **Blocking unknown**: Differences that new evidence can reduce, such as whether access can be obtained, whether the materials are sufficient, and whether the training time is realistic (these produce the next verification action); and value trade-offs the student must bear (which scholarly conversation they prefer, how narrow a claim they are willing to accept, and how they are willing to live and study).
