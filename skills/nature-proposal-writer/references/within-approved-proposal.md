# Writing Inside an Approved Grant: Deepening a Plan Within a Funded Frame

## Contents

- [Trigger conditions](#trigger-conditions)
- [Differences from compose mode](#differences-from-compose-mode)
- [Intake stage](#intake-stage)
- [Writing strategy](#writing-strategy)
- [Notes on the foundation files](#notes-on-the-foundation-files)
- [Common traps](#common-traps)


For a user writing a research plan inside an already-funded project: the grant is
approved, its framing cannot change, but the execution plan can be deepened and
made concrete.

## Trigger conditions

- The user says "the grant came through" or "they applied for it; I need to write the
  research plan to match the grant"
- The user cannot share the whole grant (sensitive material) and can only paste fragments
- The grant has a fixed section structure, blocked-out research content, and an explicit
  division of labour (your work package vs. someone else's)
- The user says "do not strike out on your own" or "the framing cannot change"

## Differences from compose mode

| Dimension | Standard compose | Writing inside an approved grant |
|---|---|---|
| Source of the research question | Distilled from a literature gap | Already given by the grant; deepen it, do not rewrite it |
| Structure of research content | Freely designed | Grant sub-content is fixed; fill in within that frame |
| Novelty | Argued independently | Embedded as a natural component, never flagged as a separate banner |
| Scientific tension | Build your own narrative arc | Deepen the tension the grant already establishes |
| Reference library | Free literature search | The grant's existing references plus the user's own review |
| Writing boundary | Defined by the user | Drawn by the grant; going beyond it needs confirmation |

## Intake stage

Grant content usually arrives in fragments as the user pastes each section, so:

1. **Collect everything before analysing**: confirm you have the abstract, state of the
   art (your portion), research content, objectives, key scientific questions, methods,
   technical route, novelty, and expected outcomes before starting to plan.
2. **Record the source location of every item**: abstract → §0, research content →
   §3.2.3, methods → §4.1.4, and so on, so you can cite them later.
3. **Identify the division of labour**: be explicit about what belongs to other work
   packages and what belongs to the current author, so you do not overstep.
4. **Extract the hard constraints**: performance targets, banned phrasings, material or
   operating-condition ranges, and formatting requirements.

## Writing strategy

### 1. Deepen inside the grant's frame; do not start over

- Keep research-content numbering identical to the grant (for example "3.2.3 (1) Key variables")
- Use the terminology the grant already defines; do not rename or regroup on your own
- When citing the grant's existing references, mark them "[n]" (matching the grant's
  reference numbering)
- Do not "surpass" the grant at the level of the scientific question — the grant's
  scientific question belongs to the team; yours is the concrete form of work package three

### 2. Put your additions at the execution level

Grants are usually vague at the research-plan level ("using methods such as …, study …").
Your room to add is in:
- **Experimental matrix**: concrete gradients, replicate counts, temperature points, time points
- **Method detail**: electrode materials, potential parameters, atmosphere ratios,
  combinations of characterization techniques
- **Decision criteria**: what counts as success, what counts as failure, and what happens after a failure
- **Independent execution strategy**: not depending on data other work packages have not produced yet

### 3. Embed your own tools naturally

For a method you have that the grant does not, do not give it its own chapter as a
novelty banner. Instead:
- Embed it as one candidate technique within an existing research task
- Embed it as an evaluation or state-monitoring tool
- Let it appear as a natural method combination in the technical route
- Write "following established methods, explore its applicability to the target system"
  rather than "this work is the first to …"

### 4. An independent execution strategy is mandatory

If the grant contains several parallel main lines, the current research plan must state:
- How input samples or data are obtained independently, without depending on results other
  work packages have not produced yet
- Where key model parameters and boundary conditions come from
- Which platform the experiments or evaluations run on
- How cross-validation happens once other work packages produce data, rather than
  making those data a prerequisite

## Notes on the foundation files

- `01_research_canon.md` needs two sources: literature facts plus **grant constraints**
  (as a separate section)
- `02_evidence_table.md` should mark which claims come from the grant, which from the
  user's own review, and which are inferences
- `03_argument_map.md` takes its scientific tension from the gap the grant already
  establishes, rather than manufacturing new tension
- `04_section_contracts.md` keeps research-content numbering identical to the grant
- `05_style_guide.md` stresses "no separate banner" and "no first-ever claims"

## Common traps

1. **Treating the grant as a literature review**: a grant is a funding application, not a
   published paper — cite it as "(grant §X.X)" and never as published literature.
2. **Overstepping into another work package**: do not design experiments or promise
   deliverables on another lead's behalf inside this plan.
3. **Writing a hypothesis as a conclusion**: a route the grant marks "yet to be verified"
   is still an unverified hypothesis in the research plan and must not become "will establish".
4. **Forgetting the fallback**: an exploratory method (electrochemical purification, say)
   must have a failure fallback.
5. **A PhD student is not the project lead, and expected outcomes are not the project KPI**:
   paper counts, patent counts, or training numbers may be whole-project targets and are
   not necessarily the right scientific deliverables for an individual research plan.
   Prefer research-level outputs: datasets, methods, process plans, or decision criteria.
6. **Infeasible technical routes leave the main line**: when the evidence shows a route is
   not viable, delete it from the core objectives and deliverables, or downgrade it
   explicitly. Whether to explain the failure in the body depends on the document's
   purpose; never use extra prose to repackage a rejected route as a deliverable main line.
