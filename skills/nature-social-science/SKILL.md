---
name: nature-social-science
description: "A workbench for academic writing and topic argumentation in the social sciences and adjacent disciplines, covering four elements: topic development, literature mapping, argument organization, and academic expression. Use for finding a thesis topic or research question, turning an interest or broad theme into a discussable research direction, literature reviews and field landscapes, distinguishing \"few studies\" from genuinely unresolved knowledge problems, designing evidence routes and claim boundaries, novelty audits and \"Reviewer 2\"-style attacks, PhD/thesis feasibility assessment, wording for supervisor conversations, or checking a paper for overclaiming and concept conflation. Also applies to the topic-selection stage and argument self-checks of thesis proposals, research proposals, and dissertations."
metadata:
  author: community contribution, adapted from the "Finding a PhD Topic with Codex" workflow
---

# Nature Social Science — Social-Science Writing and Topic Argumentation Workbench

This skill turns a practical topic-selection workflow for social-science master's and doctoral students (based on the ideas of "Finding a PhD Topic with Codex") into an executable writing and self-check process, covering quantitative, qualitative, ethnographic, archival, documentary, corpus, and digital research.

**Scope**: the social sciences and adjacent humanities disciplines. Quantitative, qualitative, ethnographic, archival, documentary, corpus, and digital research can all use it.
The judging criteria are always the same: **Is the question clear? Does the evidence match? Are the claims honest? Can this researcher actually complete the project?**

**What it does not do**: it does not generate a "correct topic" for you, does not guarantee novelty, admission, funding, publication, or thesis success,
and does not treat any method as the default answer for high-quality research. **AI confidence is not evidence; a completed form is not proof of passing.**

---

## 1. Route first: which stage is the user at?

| User request | Element | Steps | References to read |
|---|---|---|---|
| "I want to study XX" / "Help me find a thesis topic" | Topic development | Step 1 → 2 → 3 | `01-foundations.md`, `02-workflow-steps1-3.md` |
| "Has anyone done this direction?" / how to map the literature / how to draw the landscape | Literature mapping | Step 2 → 3 | `02-workflow-steps1-3.md` |
| "I have data / I want to use method M" | Topic development (false start) | Go back to Step 1 first | `01-foundations.md` §6 Two false starts |
| "Can this topic be done?" / is the evidence enough? | Argument organization + feasibility | Step 4 → 7 | `03-workflow-steps4-5.md`, `04-workflow-steps6-8.md` |
| "Help me generate a few research questions" / how to write an RQ | Topic development | Step 5 | `03-workflow-steps4-5.md` |
| "Help me think through how reviewers would attack this" / check novelty | Argument organization | Step 6 | `04-workflow-steps6-8.md` |
| "Is this conclusion overclaimed?" / grading the wording | Academic expression | Step 4 claim ceiling + terminology discipline | `09-academic-expression.md`, `07-status-terminology.md` |
| "Help me revise my draft / polish an argument paragraph" | Academic expression | Check against the claim ceiling and Red flags | `09-academic-expression.md` |
| "How do I talk to my supervisor?" / how to write proposal materials | Handoff and use | Part III | `08-usage-handoff.md` |
| Needs ready-made prompts | — | Take them by step | `05-prompt-library.md` (the single authoritative version) |
| Needs worksheet templates | — | Take them by step | `06-worksheets.md` |

**Entry check (mandatory first step)**: only an interest → Mode A; a broad topic or relationship → Mode B;
a tentative research question → Mode C (**an audit route, not an advanced route**).
When the user has only a dataset or a method preference, first ask "what unresolved phenomenon can it help us understand?"; if that cannot be answered, start from Mode A.

---

## 2. Four iron rules (keep them in every reply)

1. **Where you do not know, write "unknown"; do not let the AI fill the gap with guesses.**
2. **Actively look for contradictions, null results, reverse relationships, and alternative explanations** — not for material that supports your starting point.
3. **Keep evidence levels, evidence states, failed searches, and key unknowns**; do not flatten them into one optimistic conclusion.
4. **Update `Current Research State` at the end of each step; do not carry the whole old conversation into the next step.**

Accompanying prohibitions (write them into every prompt you give):

- Do not generate topics, titles, or hypotheses (before reaching that step);
- Do not claim that a research gap or novelty exists;
- Do not default to quantitative, qualitative, causal, or any other particular method;
- Do not write "not found in this round" as "no research exists";
- Do not present personal interest as already-proven scholarly importance;
- Do not fabricate citations, sources, or results.

---

## 3. Twelve judgements (red lines for writing self-checks)

Run every judgement about a topic or an argument through this table first. For the full version, see `01-foundations.md` §4.

| Do not conflate | Actionable check |
|---|---|
| Interest ≠ Topic | Have you marked out the phenomenon, process, and boundaries to explore? |
| Topic ≠ Research problem | Have you pointed to where exactly the field fails to explain something? |
| Research problem ≠ Research question | Have you turned the knowledge difficulty into a task that evidence can advance? |
| Research gap ≠ "few studies" | What knowledge consequence does the scarcity of studies cause? |
| Novelty ≠ nobody has studied it | Does it resolve a contradiction, mechanism, measurement, or newly answerable question? |
| Interesting ≠ Important | Beyond personal interest, whose understanding of what would the answer change? |
| Important ≠ Answerable | Is there suitable, compliant, and temporally matched evidence? |
| Available source ≠ Valid evidence | Do the fields, texts, or observations really correspond to the target concept? |
| Correlation ≠ Mechanism | Do you see the process, or only see phenomena occurring together? |
| Advanced method ≠ Strong contribution | Does the method resolve the original knowledge difficulty? |
| Feasible study ≠ PhD-worthy project | Can it sustain one core puzzle and coherent development? |
| AI judgement ≠ Researcher judgement | Which decisions require the user's values, experience, and supervisor judgement? |

---

## 4. The eight-step workflow on one page

| Step | Main output | Decision question | Gate |
|---|---|---|---|
| 1. Research Search Space | One-page search space | Are the concepts and boundaries sufficient for searching? | PASS / REVISE / STOP |
| 2. Research Landscape | Field landscape | Do you see multiple problems, explanations, and counterevidence? | Same as above |
| 3. Unresolved Problems | 3–7 problem cards | Is there consequential knowledge uncertainty? | Same as above |
| 4. Evidence Map | 1–3 evidence routes | Can the core problem be observed while holding the claim ceiling? | Same as above |
| 5. Candidate RQs | 6–12 candidate RQ cards | Are there substantively different questions that can be attacked? | Same as above (PARK comes into use) |
| 6. Academic Survival | Novelty Audit + Reviewer 2 | Do the candidates survive academic attack? | Same as above |
| 7. PhD Feasibility | Feasibility dossier | Are there no unhandled hard failures, and can it develop into a PhD? | Same as above |
| 8. Final Shortlist | At most three Topic Cards | Can you clearly state the trade-offs and the next verification? | Same as above |

> Step 5 briefly expands the candidates and then narrows them again, so **this is not a purely linear pipeline**.

**Fallback rule**: if the design can only provide a weak proxy, the wrong unit, or an unsuitable time frame → go back to Question;
if even the knowledge consequence of the problem disappears → go back to Problem.

---

## 5. Five status systems (do not merge them into one score)

| What is being asked | Which system | Values |
|---|---|---|
| Can I move to the next step? | **Workflow Gate** | PASS / REVISE / STOP (+ PARK) |
| How far has this evidence route been verified? | **Evidence State** | NAMED / DOCUMENTED / ACCESS-CONFIRMED / TESTED |
| What happened to this candidate after academic attack? | **Academic Survival** | SURVIVE / REDESIGN / PARK / REJECT |
| What is the current state of this hard condition? | **PhD Feasibility Dependency** | CONFIRMED / RESOLVABLE DEPENDENCY / UNKNOWN / FAIL |
| Can this candidate enter the final comparison? | **PhD Feasibility Disposition** | PROCEED TO COMPARISON / REDESIGN / PARK / REJECT |

**The six inequalities that must not be flattened**:

- `UNKNOWN ≠ PASS` — an unknown needs a verification action, not an optimistic interpretation.
- `DOCUMENTED ≠ ACCESS-CONFIRMED` — an official document saying that a source exists does not mean the user already meets the eligibility, permission, location, cost, and ethics conditions.
- `SURVIVE ≠ novel` — passing one bounded attack does not prove that no similar study exists anywhere in the world.
- `PARK ≠ bad idea` — what is missing is decisive evidence or conditions, not the idea itself.
- `PASS ≠ permanent approval` — new literature, changes in access, ethics opinions, or empirical test results can all turn it into REVISE or STOP.
- `REJECT ≠ wasted work` — the rejection record preserves the closest prior work, failure conditions, and boundaries, and can prevent repeating the same mistake later.

**Do not create a "composite status".** A candidate can perfectly well be, at the same time:
Step 6 SURVIVE, evidence DOCUMENTED, access dependency UNKNOWN, Step 7 disposition PARK, and current-step Gate REVISE.
These labels do not contradict each other; they answer different questions. See `07-status-terminology.md` for details.

---

## 6. Working rhythm (repeat these five beats at every step)

1. Read the current section and confirm this step's **purpose and Gate**;
2. Find the corresponding prompt in `05-prompt-library.md` and prepare only the `Required input`;
3. Write the output into the corresponding worksheet in `06-worksheets.md`; **do not treat a long conversation as the final record**;
4. Review the result with the quality checks and Red flags; **stop when human judgement is needed**;
5. Update `Current Research State`, then move to the next step or pause for now according to `08-usage-handoff.md`.

**Context control**: at each step transition, carry only the `Carry forward` content and actively drop the `Leave behind` content.
`08-usage-handoff.md` gives, for each of the nine handoffs, what to carry, what to drop, which judgement must be made by the user,
and which kinds of unknowns block progress.

---

## 7. When you must stop and bring in a human

When you cannot judge how much weight a debate carries in this discipline, when key full texts or source documentation cannot be obtained, when the research involves sensitive participants or high-risk materials,
when the cost of learning a method is unclear, or when the project depends on a particular supervisor, institution, or data provider — **hand the current card to the right person**.

AI can help you prepare the questions; **it cannot grant permission on their behalf**.

For typical scenarios and methods for handing off to a human, see `08-usage-handoff.md` and `01-foundations.md` §5 "When to bring in a human".

---

## 8. Usage conventions

- **How the prompts refer to the assistant**: the prompts in `05-prompt-library.md` are originals **kept verbatim**; in the text they say "I am using Codex".
  Copy them directly; if you use them in another agent, you may replace `Codex` with the current assistant's name and leave every other word unchanged.
- **The single authoritative version of the prompts is `05-prompt-library.md`**. The "Short preview" in each step file is only for explanation; do not create a separate version to maintain in parallel.
- **Quick / Deep tiers**: Steps 2, 4, 6, and 7 offer two tiers, Quick Run and Deep Run.
  Quick Run reduces the first-pass workload; it **does not lower the evidence, ethics, access, or hard-failure standards**.
- **Do not treat a long conversation as the record**: every conclusion must land in the corresponding worksheet in `06-worksheets.md` and in `Current Research State`.
- **Write "unknown" for anything uncertain**; do not accept optimistic gap-filling from anyone (including yourself).

---

## 9. Reference file index

The following nine files are all in this skill's `references/` directory; read only the one the current step needs.

| File | Contents |
|---|---|
| `01-foundations.md` | Core concepts, six easily conflated concepts, twelve judgements, capability boundaries, evidence levels, the three entry modes, Gate definitions, Funnel |
| `02-workflow-steps1-3.md` | Step 1 search space / Step 2 field landscape (core of literature mapping) / Step 3 unresolved problems |
| `03-workflow-steps4-5.md` | Step 4 evidence map and claim ceiling / Step 5 candidate research questions |
| `04-workflow-steps6-8.md` | Step 6 academic attack (Novelty Audit + Reviewer 2) / Step 7 feasibility / Step 8 final shortlist |
| `05-prompt-library.md` | All copyable prompts (**the single authoritative version**) |
| `06-worksheets.md` | 11 worksheet templates |
| `07-status-terminology.md` | Five status systems + terminology mini reference + Current Research State |
| `08-usage-handoff.md` | Using the shortlist, supervisor communication, the nine handoffs, resume rules |
| `09-academic-expression.md` | **Academic expression discipline**: claim ceiling, verb–evidence matching, honest-wording table, Red flags for each step (required reading when drafting and revising) |

**Do only four things while using it**: write "unknown" where you do not know; ask for counterevidence; keep evidence levels and failure records; update the state sheet at every step.
