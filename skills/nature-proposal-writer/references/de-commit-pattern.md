# The De-commit Pattern

When a proposal is written inside the frame of an already-funded grant, the most
common mistake is writing an "exploratory direction" as a "core deliverable".
De-committing is not deleting content; it is calibrating the commitment level to the
strength of the evidence.

## Trigger conditions

- The grant is already awarded and the proposal deepens work inside its frame
- The system carries a fundamental theoretical, chemical, engineering, or ethical
  constraint that stops the original route from supporting a high-intensity commitment
- The supervisor has explicitly asked not to strike out in a new direction

## Three commitment levels

| Level | Definition | How to write it |
|---|---|---|
| **Deliverable main line** | Well supported by the literature and experimentally feasible → must be achieved | "Establish …", "Determine …" |
| **Cautious exploration** | Literature hints exist but transfer to this system is risky → attempt, no guarantee | "Explore the feasibility of …", "Test whether … holds" |
| **Boundary confirmation** | Answers only "can this be done", with no optimization | "Determine the operating window and Go/No-Go criteria for …" |

## Procedure

1. **List every claim** and assign each a commitment level.
2. **Shrink the main line**: keep only deliverable main-line items as the core output.
3. **Downgrade exploration**: move the former "core innovation" to "cautious
   exploration", adding failure criteria and a fallback.
4. **Make boundaries explicit**: write out "if X proves infeasible → fall back to route Y".
5. **Rewrite the main-line sentences**: every positioning sentence in the document
   must reflect the downgraded commitment structure.

## Worked example: a high-risk intervention route

**Before downgrading**: Method X is the core route and will achieve active control of
the target variable and yield a stable process.

**After downgrading**: Method X is used for state identification and feasibility-boundary
confirmation; active control and process optimization begin only after the Go/No-Go
criteria are met.

**Reasoning chain**:

- The existing literature only demonstrates that method X can measure the relevant state;
- In the target system, the intervention may simultaneously change key boundary conditions;
- Current evidence cannot separate the target effect from that system perturbation;
- Therefore position method X as a monitoring and boundary-verification tool, and keep
  the well-evidenced baseline route as the main line.

## Full workflow with professor review

```
proposal draft -> professor Convener (2-3 specialists)
    -> revision brief (P0/P1/P2 graded)
    -> discussion with the user + direction confirmed
    -> revision instructions -> external editor (GPT/Codex)
    -> user's own edits
    -> final draft
```

Not every proposal needs the whole chain — start the de-commit process only when the
professor review finds a P0-level commitment problem.
