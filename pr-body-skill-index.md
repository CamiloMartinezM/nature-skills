## Summary

Adds a small validator that checks the main README skill index against the actual `skills/` directory layout.

## What it checks

- README skill index count matches the number of triggerable skills
- every triggerable skill appears in the README index table
- each index link points to an existing skill README
- `nature-shared` stays excluded from the triggerable skill count

## Validation

Ran locally:

```text
Skill index validation passed: 17 triggerable skills, 17 listed entries.
```
