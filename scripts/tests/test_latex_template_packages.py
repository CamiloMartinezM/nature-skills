"""LaTeX templates load no package they do not use.

setspace is not part of a small TeX installation. A template that loads it without using one of
its commands or environments cannot be compiled there, for no gain.
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOADS_SETSPACE = re.compile(r"\\usepackage(?:\[[^\]]*\])?\{[^}]*\bsetspace\b[^}]*\}")
USES_SETSPACE = re.compile(
    r"\\(?:setstretch|onehalfspacing|doublespacing|singlespacing)\b"
    r"|\\begin\{(?:spacing|singlespace|onehalfspace|doublespace)\*?\}"
)


def templates() -> list[Path]:
    return sorted(ROOT.glob("skills/*/templates/**/*.tex"))


def test_there_are_templates_to_check():
    assert len(templates()) >= 4


def test_a_template_that_loads_setspace_uses_it():
    unused = [
        str(path.relative_to(ROOT))
        for path in templates()
        if LOADS_SETSPACE.search(text := path.read_text(encoding="utf-8")) and not USES_SETSPACE.search(text)
    ]
    assert unused == []


def test_the_patterns_recognise_the_ways_setspace_is_loaded_and_used():
    for line in (
        "\\usepackage{setspace}",
        "\\usepackage[onehalfspacing]{setspace}",
        "\\usepackage{xcolor,setspace}",
    ):
        assert LOADS_SETSPACE.search(line), line
    assert not LOADS_SETSPACE.search("\\usepackage{geometry}")
    for line in (
        "\\setstretch{1.2}",
        "\\onehalfspacing",
        "\\begin{spacing}{1.5}",
        "\\begin{doublespace}",
    ):
        assert USES_SETSPACE.search(line), line
