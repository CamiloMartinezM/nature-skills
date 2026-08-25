# GPT Revision Handoff Pattern

Use this template to produce structured revision instructions when the user revises a proposal with an external LLM (GPT, Codex, and similar).

## When to use it

- The user says "have GPT revise it" or "hand it to Codex"
- The proposal review is finished and the revision points need collecting into a standalone instruction file
- The external LLM needs the full set: task brief + original draft + revision instructions

## Instruction file structure

```
# <Project name> — Revision points (instructions for GPT)
> Based on the [date] discussion rounds and the professor review conclusions

## 1. Core positioning change
[One-sentence new positioning: old positioning -> new positioning]

## 2–N. Revision points, one by one
[Ordered by P0/P1/P2 priority]
Each item contains: problem in the draft -> change to -> exact location

## Last. Final main-line sentence
[Replaces the draft's positioning paragraph]
```

## Principles

- **P0 before P1**: GPT revises in priority order
- **Give the exact location**: name the § number and the original wording; do not make GPT hunt for it
- **Give replacement text**: give a direction where you are unsure, and the exact sentence where you are not
- **Mark what stays**: tell GPT explicitly which structures and phrasings must not change
- **All three parts are required**: task-brief summary + original draft + revision instructions

## File naming

`revision_briefs/gpt-revision-instructions_YYYY-MM-DD.md`

## Delivery checks

- The revision instructions depend on no implicit context from the current session.
- Every P0 and P1 item carries a draft location and an acceptance criterion.
- Terminology and version are consistent across the task-brief summary, the draft, and the instructions.
