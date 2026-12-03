#!/usr/bin/env python3
"""Regression tests for preparing a bundle from a nature-reader source map."""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


sys.dont_write_bytecode = True
SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPT_PATH = SKILL_DIR / "scripts" / "prepare_paper.py"
SPEC = importlib.util.spec_from_file_location("nature_paper_card_prepare_reader", SCRIPT_PATH)
assert SPEC and SPEC.loader
PREPARE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PREPARE)

# The schema these fixtures follow lives in the sibling nature-reader skill.
READER_REFERENCES = SKILL_DIR.parent / "nature-reader" / "references"

TITLE = "Boundary-aware pretraining improves grain segmentation"
ABSTRACT = (
    "Here we show that a boundary-aware pretraining objective reduces the annotation "
    "budget needed for accurate grain segmentation by a factor of four."
)
RESULT = (
    "With 50 annotated micrographs the network reaches a boundary F1 score of 0.91, "
    "compared with 0.84 for the same architecture trained from scratch (Table 1)."
)
FIGURE_CAPTION = (
    "Fig. 1 | Boundary-aware pretraining. a, Micrographs are masked along predicted ridges."
)
TABLE_ROWS = "Method | Boundary F1\nFrom scratch | 0.84\nBoundary-aware pretraining | 0.91"
TABLE_CAPTION = "Table 1 | Segmentation accuracy on held-out micrographs."
LEAD_IN = "The pretraining objective weights the reconstruction error of each masked pixel:"
LATEX = (
    r"\mathcal{L}_{\mathrm{b}} = \frac{1}{N} \sum_{i=1}^{N} w_i \lVert x_i - \hat{x}_i \rVert^2"
)
SYMBOLS = (
    "where $x_i$ is the intensity of pixel $i$ and $w_i$ decays with the distance "
    "to the nearest ridge."
)


def text_block(
    block_id: str,
    page: int | None,
    block_type: str,
    order: int,
    text: str,
    *,
    refs: tuple[str, ...] = (),
    insert_after: str | None = None,
) -> dict:
    return {
        "id": block_id,
        "page": page,
        "type": block_type,
        "order": order,
        "original_text": text,
        "bbox": [54, 80, 541, 120],
        "confidence": "high",
        "refs": list(refs),
        "insert_after": insert_after,
    }


def equation_block(
    block_id: str,
    page: int,
    order: int,
    number: str | None,
    latex: str | None,
    image_path: str | None = None,
) -> dict:
    return {
        "id": block_id,
        "page": page,
        "type": "equation",
        "order": order,
        "equation_number": number,
        "latex": latex,
        "bbox": [150, 116, 445, 158],
        "confidence": "high" if latex else "low",
        "image_path": image_path,
    }


def reader_source_map(
    figure_caption: str = FIGURE_CAPTION, table_caption: str = TABLE_CAPTION
) -> dict:
    """Return a three-page source map in the shape nature-reader documents."""
    return {
        "paper": {
            "title": TITLE,
            "venue": "Fictional Journal of Microscopy",
            "source_type": "pdf",
            "language": "en",
            "source_path": "paper.pdf",
        },
        "blocks": [
            text_block("S001", 1, "heading", 1, "Abstract"),
            text_block("S002", 1, "paragraph", 2, ABSTRACT, insert_after="S001"),
            text_block("S003", 2, "heading", 3, "Results", insert_after="S002"),
            text_block(
                "S004", 2, "paragraph", 4, RESULT, refs=("F001", "T001"), insert_after="S003"
            ),
            text_block(
                "C001", 2, "caption", 5, figure_caption, refs=("F001",), insert_after="S004"
            ),
            text_block("T001", 2, "table", 6, TABLE_ROWS, insert_after="C001"),
            text_block(
                "C002", 2, "caption", 7, table_caption, refs=("T001",), insert_after="T001"
            ),
            text_block("S005", 3, "heading", 8, "Methods", insert_after="C002"),
            text_block("S006", 3, "paragraph", 9, LEAD_IN, insert_after="S005"),
            equation_block("E001", 3, 10, "1", LATEX),
            text_block("S007", 3, "paragraph", 11, SYMBOLS, insert_after="E001"),
        ],
        "pages": [
            {"page": 1, "block_ids": ["S001", "S002"]},
            {"page": 2, "block_ids": ["S003", "S004", "C001", "T001", "C002"]},
            {"page": 3, "block_ids": ["S005", "S006", "E001", "S007"]},
        ],
        "figures": [
            {
                "id": "F001",
                "page": 2,
                "caption_id": "C001",
                "image_path": "assets/fig1.png",
                "bbox": [54, 190, 541, 414],
                "placement_hint": "near_first_mention",
                "placed_after": "S004",
                "alt_text": "Two-panel schematic of the pretraining objective.",
            }
        ],
        "equations": [
            {
                "id": "E001",
                "page": 3,
                "equation_number": "1",
                "latex": LATEX,
                "bbox": [150, 116, 445, 158],
                "confidence": "high",
                "image_path": None,
            }
        ],
        "glossary": [
            {
                "term": "boundary F1 score",
                "definition": "Harmonic mean of precision and recall on boundary pixels.",
                "first_use": "S002",
                "variants": ["boundary F1"],
                "note": "",
            }
        ],
    }


def prepare(source_map: dict | list) -> dict:
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "source_map.json"
        source.write_text(json.dumps(source_map), encoding="utf-8")
        bundle = PREPARE.prepare_source_map(source)
        bundle["validation"] = PREPARE.validate_bundle(bundle)
        return bundle


class ReaderSourceMapTests(unittest.TestCase):
    def test_block_text_is_read_from_original_text(self) -> None:
        source_map = reader_source_map()
        bundle = prepare(source_map)

        self.assertEqual([page["pdf_page"] for page in bundle["pages"]], [1, 2, 3])
        self.assertEqual(bundle["pages"][0]["text"], "Abstract\n" + ABSTRACT)
        self.assertIn(RESULT, bundle["pages"][1]["text"])
        self.assertIn(TABLE_ROWS, bundle["pages"][1]["text"])
        self.assertEqual(bundle["unlocated_blocks"], [])
        self.assertEqual(
            bundle["locator_summary"]["verified_page_blocks"], len(source_map["blocks"])
        )
        self.assertEqual(
            [section["title"] for section in bundle["sections"]],
            ["Abstract", "Results", "Methods"],
        )
        self.assertEqual(bundle["validation"]["errors"], [])
        self.assertEqual(bundle["validation"]["recommended_locator_mode"], "structure-grounded")

    def test_block_without_a_page_keeps_its_reader_id_and_type(self) -> None:
        # A reader built from pasted text has no page numbers.
        source_map = reader_source_map()
        source_map.update(pages=[], figures=[], equations=[])
        source_map["blocks"] = [text_block("S002", None, "paragraph", 1, ABSTRACT)]
        bundle = prepare(source_map)

        self.assertEqual(bundle["pages"], [])
        self.assertEqual(len(bundle["unlocated_blocks"]), 1)
        block = bundle["unlocated_blocks"][0]
        self.assertEqual(
            (block["id"], block["block_type"], block["locator_status"], block["text"]),
            ("S002", "paragraph", "missing", ABSTRACT),
        )
        self.assertEqual(bundle["validation"]["recommended_locator_mode"], "structure-grounded")

    def test_paper_object_supplies_the_document_title(self) -> None:
        bundle = prepare(reader_source_map())

        self.assertEqual(bundle["metadata"]["title"], TITLE)
        self.assertEqual(bundle["metadata"]["venue"], "Fictional Journal of Microscopy")
        self.assertNotIn("document title is unavailable", bundle["validation"]["warnings"])

    def test_metadata_object_keeps_precedence_over_paper(self) -> None:
        source_map = reader_source_map()
        source_map["metadata"] = {"title": "Title from metadata"}
        bundle = prepare(source_map)

        self.assertEqual(bundle["metadata"], {"title": "Title from metadata"})

    def test_equation_block_keeps_its_latex_and_printed_number(self) -> None:
        bundle = prepare(reader_source_map())

        self.assertEqual(
            bundle["pages"][2]["text"],
            "\n".join(["Methods", LEAD_IN, f"{LATEX} (1)", SYMBOLS]),
        )
        self.assertEqual(
            bundle["evidence_inventory"]["equations"],
            [
                {
                    "id": "Equation 1",
                    "context": f"{LATEX} (1)",
                    "pdf_page": 3,
                    "printed_page": None,
                }
            ],
        )
        self.assertNotIn(
            "no figures, tables, or equations were detected", bundle["validation"]["warnings"]
        )

    def test_equation_block_is_completed_from_the_equations_list(self) -> None:
        # The reader's validator joins `blocks` and `equations` by ID, so the
        # LaTeX may live in either place.
        source_map = reader_source_map()
        index = [block["id"] for block in source_map["blocks"]].index("E001")
        source_map["blocks"][index] = text_block("E001", 3, "equation", 10, "")
        bundle = prepare(source_map)

        self.assertEqual(
            bundle["pages"][2]["text"],
            "\n".join(["Methods", LEAD_IN, f"{LATEX} (1)", SYMBOLS]),
        )
        self.assertEqual(
            [item["id"] for item in bundle["evidence_inventory"]["equations"]], ["Equation 1"]
        )

    def test_equations_list_never_overrides_what_the_block_states(self) -> None:
        source_map = reader_source_map()
        source_map["equations"][0].update(page=1, equation_number="9", latex="x = y")
        bundle = prepare(source_map)

        self.assertEqual(bundle["pages"][0]["text"], "Abstract\n" + ABSTRACT)
        self.assertEqual(
            bundle["pages"][2]["text"],
            "\n".join(["Methods", LEAD_IN, f"{LATEX} (1)", SYMBOLS]),
        )

    def test_equation_listed_only_under_equations_is_kept(self) -> None:
        source_map = reader_source_map()
        source_map["blocks"] = [block for block in source_map["blocks"] if block["id"] != "E001"]
        bundle = prepare(source_map)

        self.assertEqual(
            bundle["pages"][2]["text"],
            "\n".join(["Methods", LEAD_IN, SYMBOLS, f"{LATEX} (1)"]),
        )
        self.assertEqual(
            bundle["evidence_inventory"]["equations"],
            [
                {
                    "id": "Equation 1",
                    "context": f"{LATEX} (1)",
                    "pdf_page": 3,
                    "printed_page": None,
                }
            ],
        )

    def test_image_only_equation_keeps_its_printed_number(self) -> None:
        source_map = reader_source_map()
        source_map["blocks"].append(
            equation_block("E002", 3, 12, "2", None, "assets/equations/E002.png")
        )
        source_map["blocks"].append(
            equation_block("E003", 3, 13, None, None, "assets/equations/E003.png")
        )
        bundle = prepare(source_map)

        self.assertEqual(
            [item["id"] for item in bundle["evidence_inventory"]["equations"]],
            ["Equation 1", "Equation 2"],
        )
        self.assertEqual(bundle["evidence_inventory"]["equations"][1]["pdf_page"], 3)
        self.assertTrue(bundle["pages"][2]["text"].endswith(SYMBOLS + "\n(2)"))

    def test_caption_block_does_not_absorb_the_following_blocks(self) -> None:
        bundle = prepare(
            reader_source_map(
                figure_caption="Figure 1: Micrographs are masked along predicted ridges.",
                table_caption="Table 1: Segmentation accuracy on held-out micrographs.",
            )
        )

        self.assertEqual(
            bundle["evidence_inventory"]["figures"],
            [
                {
                    "id": "Figure 1",
                    "caption": "Micrographs are masked along predicted ridges.",
                    "pdf_page": 2,
                    "printed_page": None,
                }
            ],
        )
        self.assertEqual(
            bundle["evidence_inventory"]["tables"],
            [
                {
                    "id": "Table 1",
                    "caption": "Segmentation accuracy on held-out micrographs.",
                    "pdf_page": 2,
                    "printed_page": None,
                }
            ],
        )

    def test_pipe_captions_as_the_reader_prints_them_are_inventoried(self) -> None:
        bundle = prepare(reader_source_map())

        self.assertEqual(
            bundle["evidence_inventory"]["figures"],
            [
                {
                    "id": "Figure 1",
                    "caption": FIGURE_CAPTION.split(" | ", 1)[1],
                    "pdf_page": 2,
                    "printed_page": None,
                }
            ],
        )
        self.assertEqual(
            bundle["evidence_inventory"]["tables"],
            [
                {
                    "id": "Table 1",
                    "caption": TABLE_CAPTION.split(" | ", 1)[1],
                    "pdf_page": 2,
                    "printed_page": None,
                }
            ],
        )

    def test_caption_stays_in_its_block_whatever_the_text_field(self) -> None:
        caption = "Figure 1: Overview of the method."
        bundle = prepare(
            {
                "metadata": {"title": "Older source map"},
                "blocks": [
                    {"id": "C001", "page": 2, "text": caption},
                    {"id": "S002", "page": 2, "text": RESULT},
                ],
            }
        )

        self.assertEqual(bundle["pages"][0]["text"], caption + "\n" + RESULT)
        self.assertEqual(
            bundle["evidence_inventory"]["figures"][0]["caption"], "Overview of the method."
        )

    def test_older_text_fields_remain_accepted(self) -> None:
        for field in ("original", "source_text", "text", "content"):
            with self.subTest(field=field):
                bundle = prepare({"blocks": [{"id": "S001", "page": 1, field: ABSTRACT}]})

                self.assertEqual(bundle["pages"][0]["text"], ABSTRACT)

    def test_cli_accepts_a_reader_source_map(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source_map.json"
            output = root / "source_bundle.json"
            source.write_text(json.dumps(reader_source_map()), encoding="utf-8")

            result = subprocess.run(
                [sys.executable, str(SCRIPT_PATH), str(source), "--output", str(output)],
                check=False,
                capture_output=True,
                text=True,
            )
            bundle = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Pages: 3", result.stdout)
        self.assertIn("Equations: 1", result.stdout)
        self.assertEqual(bundle["validation"]["status"], "valid")
        self.assertEqual(bundle["source_type"], "source_map")


def documented_example(name: str, marker: str) -> dict:
    """Return the JSON example that contains `marker` from a nature-reader reference."""
    text = (READER_REFERENCES / name).read_text(encoding="utf-8")
    for example in re.findall(r"```json\n(.*?)\n```", text, re.S):
        parsed = json.loads(example)
        if marker in parsed:
            return parsed
    raise AssertionError(f"{name} no longer documents a JSON example with `{marker}`")


@unittest.skipUnless(
    READER_REFERENCES.is_dir(), "nature-reader is not installed next to this skill"
)
class ReaderSchemaContractTests(unittest.TestCase):
    """Fail when nature-reader renames a field that prepare_paper.py reads."""

    def test_fixture_uses_only_fields_the_reader_documents(self) -> None:
        spec = documented_example("output-spec.md", "blocks")
        equation_spec = documented_example("equation-handling.md", "latex")
        fixture = reader_source_map()

        self.assertLessEqual(set(fixture), set(spec))
        self.assertLessEqual(set(fixture["paper"]), set(spec["paper"]))
        for key in ("pages", "figures", "equations", "glossary"):
            for item in fixture[key]:
                self.assertLessEqual(set(item), set(spec[key][0]), key)
        documented_types = set(spec["blocks"][0]["type"].split("|"))
        for block in fixture["blocks"]:
            self.assertIn(block["type"], documented_types)
            documented = equation_spec if block["type"] == "equation" else spec["blocks"][0]
            self.assertLessEqual(set(block), set(documented), block["id"])

    def test_documented_text_block_survives_preparation(self) -> None:
        spec = documented_example("output-spec.md", "blocks")
        block = spec["blocks"][0]
        self.assertIn("original_text", block)
        self.assertIn("title", spec["paper"])
        block["original_text"] = ABSTRACT
        spec["paper"]["title"] = TITLE
        bundle = prepare(spec)

        self.assertEqual(bundle["pages"][0]["pdf_page"], block["page"])
        self.assertEqual(bundle["pages"][0]["text"], ABSTRACT)
        self.assertEqual(bundle["metadata"]["title"], TITLE)

    def test_documented_equation_block_survives_preparation(self) -> None:
        block = documented_example("equation-handling.md", "latex")
        self.assertEqual(block["type"], "equation")

        self.assertEqual(
            PREPARE.source_block_text(block),
            f"{block['latex']} ({block['equation_number']})",
        )


if __name__ == "__main__":
    unittest.main()
