#!/usr/bin/env python3
"""Regression tests for how the auditor finds an inventoried item in a card."""

from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


sys.dont_write_bytecode = True
SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_paper_card.py"
SPEC = importlib.util.spec_from_file_location("nature_paper_card_audit_labels", SCRIPT_PATH)
assert SPEC and SPEC.loader
AUDITOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDITOR)


def card(mentions: str) -> str:
    lines = ["# Card", "> locator-mode: page-grounded"] + ["> field: supplied"] * 6
    for number in range(1, 17):
        lines += [f"## {number:02d} Section", f"[Paper: PDF p. 1, {mentions}]"]
    lines.append("Innovation status: hypothesis; validation: test; failure mode: confounding.")
    return "\n".join(lines)


def missing_items(mentions: str, inventory: dict) -> dict:
    """Return the IDs the auditor misses in a card that cites `mentions`."""
    bundle = {"page_count": 1, "pages": [{"pdf_page": 1}], "evidence_inventory": inventory}
    report = AUDITOR.audit(card(mentions), bundle, "page-grounded")
    return {
        finding["code"]: finding["details"]["missing"]
        for finding in report["findings"]
        if finding["code"].endswith("_coverage") and finding["level"] == "error"
    }


def inventory(figures: tuple[str, ...] = (), tables: tuple[str, ...] = (), **others: list) -> dict:
    return {
        "figures": [{"id": item_id} for item_id in figures],
        "tables": [{"id": item_id} for item_id in tables],
        "equations": [],
        **others,
    }


class ItemLabelTests(unittest.TestCase):
    def test_chapter_and_appendix_numbers_accept_the_short_label(self) -> None:
        items = inventory(figures=("Figure 3.4", "Figure A1"), tables=("Table 2.1",))

        self.assertEqual(missing_items("Fig. 3.4, Fig. A1, Table 2.1", items), {})
        self.assertEqual(missing_items("Figure 3.4, Figure A1, Table 2.1", items), {})
        self.assertEqual(
            missing_items("Fig. 3, Fig. A2, Table 2", items),
            {"figures_coverage": ["Figure 3.4", "Figure A1"], "tables_coverage": ["Table 2.1"]},
        )

    def test_roman_numeral_is_matched_as_a_whole(self) -> None:
        items = inventory(tables=("Table I", "Table II"))

        self.assertEqual(missing_items("Table I, Table II", items), {})
        self.assertEqual(missing_items("TABLE I; Table II.", items), {})
        # Neither "Table II" nor "the table is" mentions Table I.
        self.assertEqual(
            missing_items("Table II, where the table is short", items),
            {"tables_coverage": ["Table I"]},
        )
        self.assertEqual(
            missing_items("Table III", items), {"tables_coverage": ["Table I", "Table II"]}
        )

    def test_arabic_numbers_and_panel_letters_are_found_as_before(self) -> None:
        items = inventory(figures=("Figure 1", "Figure 2a"), tables=("Table 1",))

        self.assertEqual(missing_items("Fig. 1b, Fig. 2a-c, Table 1", items), {})
        self.assertEqual(missing_items("Figure 1, Figure 2a, Table 1", items), {})
        self.assertEqual(
            missing_items("Fig. 2b, Table 2", items),
            {"figures_coverage": ["Figure 1", "Figure 2a"], "tables_coverage": ["Table 1"]},
        )

    def test_other_display_items_are_not_required(self) -> None:
        items = inventory(
            figures=("Figure 1",),
            other_display_items=[{"id": "Scheme 1"}, {"id": "Box 1"}, {"id": "Algorithm 1"}],
            extended_data=[{"id": "Extended Data Figure 1"}],
        )

        self.assertEqual(missing_items("Fig. 1", items), {})


if __name__ == "__main__":
    unittest.main()
