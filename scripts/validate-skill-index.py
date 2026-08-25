#!/usr/bin/env python3
"""Validate the main README skill index against the skills/ directory.

Checks:
- the number of listed triggerable skills matches the skill index count
- every non-support skill appears in the README table
- every index entry points to an existing skill README
- nature-shared stays excluded from the triggerable skill count
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
SUPPORT_ONLY = {"nature-shared"}
INDEX_RE = re.compile(r"^\| \[`([^`]+)`\]\((skills/[^)]+/README\.md)\) \|", re.M)
PLACEHOLDER_SKILL = "nature-<topic>"


def filter_entries(entries):
    return [item for item in entries if item[0] != PLACEHOLDER_SKILL]

def expected_skill_list(skills):
    return [s for s in skills if s not in SUPPORT_ONLY]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def parse_index(text: str):
    return INDEX_RE.findall(text)


def main() -> int:
    errors: list[str] = []
    skills = sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir())
    triggerable = [s for s in skills if s not in SUPPORT_ONLY]

    readme = read_text(ROOT / "README.md")
    index = filter_entries(parse_index(readme))

    if len(index) != len(triggerable):
        errors.append(
            f"README.md index count {len(index)} does not match triggerable skills {len(triggerable)}"
        )

    names = [name for name, _ in index]

    expected = expected_skill_list(skills)
    if names != expected:
        missing = [s for s in expected if s not in names]
        extra = [s for s in names if s not in expected]
        if missing:
            errors.append(f"README skill index missing: {missing}")
        if extra:
            errors.append(f"README skill index has unexpected entries: {extra}")

    for name, rel in index:
        target = ROOT / rel
        if not target.exists():
            errors.append(f"Missing index target: {rel} for {name}")

    if "nature-shared" in names:
        errors.append("nature-shared must not appear in the triggerable skill index")

    if errors:
        print("Skill index validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        f"Skill index validation passed: {len(triggerable)} triggerable skills, "
        f"{len(index)} listed entries."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
