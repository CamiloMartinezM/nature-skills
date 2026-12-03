#!/usr/bin/env python3
"""Regression tests for the figure and table caption inventory."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


sys.dont_write_bytecode = True
SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "prepare_paper.py"
SPEC = importlib.util.spec_from_file_location("nature_paper_card_prepare_captions", SCRIPT_PATH)
assert SPEC and SPEC.loader
PREPARE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PREPARE)

EM_DASH = "\N{EM DASH}"
EN_DASH = "\N{EN DASH}"
NO_ITEMS = {"figures": [], "tables": [], "extended_data": [], "supplementary": []}


def item(item_id: str, caption: str, page: int | None = 1) -> dict:
    return {"id": item_id, "caption": caption, "pdf_page": page, "printed_page": None}


def page_inventory(*pages: list[str]) -> dict:
    """Inventory PDF pages given as the lines of their text layer."""
    return PREPARE.evidence_from_pages(
        [
            {"pdf_page": number, "printed_page": None, "text": "\n".join(lines)}
            for number, lines in enumerate(pages, start=1)
        ]
    )


def reader_block(block_id: str, page: int | None, block_type: str, text: str) -> dict:
    """Return a block in the shape nature-reader documents for source_map.json."""
    return {
        "id": block_id,
        "page": page,
        "type": block_type,
        "order": 1,
        "original_text": text,
        "bbox": [54, 80, 541, 120],
        "confidence": "high",
        "refs": [],
        "insert_after": None,
    }


def source_map_bundle(blocks: list[dict]) -> dict:
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "source_map.json"
        source.write_text(
            json.dumps({"paper": {"title": "Test paper"}, "blocks": blocks}), encoding="utf-8"
        )
        bundle = PREPARE.prepare_source_map(source)
        bundle["validation"] = PREPARE.validate_bundle(bundle)
        return bundle


def ids(inventory: dict) -> dict:
    """Return the IDs in each caption list, leaving the equations out."""
    return {
        key: [entry["id"] for entry in entries]
        for key, entries in inventory.items()
        if key != "equations"
    }


class PdfTextCaptionTests(unittest.TestCase):
    """Captions in a PDF text layer, where nothing marks a line as a caption."""

    def test_each_separator_style_opens_a_caption(self) -> None:
        figure_labels = {
            "colon": "Figure 1: ",
            "pipe": "Fig. 1 | ",
            "period": "Fig. 1. ",
            "period after Figure": "Figure 1. ",
            "period without the abbreviation point": "Fig 1. ",
            "upper case": "FIG. 1. ",
            "em dash": f"Figure 1 {EM_DASH} ",
            "unspaced em dash": f"Figure 1{EM_DASH}",
            "spaced en dash": f"Figure 1 {EN_DASH} ",
            "spaced hyphen": "Figure 1 - ",
        }
        for style, label in figure_labels.items():
            with self.subTest(style=style):
                inventory = page_inventory([label + "Masking along predicted ridges."])

                self.assertEqual(
                    inventory["figures"], [item("Figure 1", "Masking along predicted ridges.")]
                )
                self.assertEqual(inventory["tables"], [])

        table_labels = {"colon": "Table 1: ", "pipe": "Table 1 | ", "period": "Table 1. "}
        for style, label in table_labels.items():
            with self.subTest(style=f"table {style}"):
                inventory = page_inventory([label + "Segmentation accuracy."])

                self.assertEqual(inventory["tables"], [item("Table 1", "Segmentation accuracy.")])
                self.assertEqual(inventory["figures"], [])

    def test_extended_data_and_supplementary_items_have_their_own_lists(self) -> None:
        inventory = page_inventory(
            [
                "Fig. 1 | Boundary-aware pretraining.",
                "Table 1 | Segmentation accuracy.",
                "Extended Data Fig. 1 | Masking schedule.",
                "Extended Data Fig. 10 | Imaging conditions.",
                "Extended Data Fig. 2 | Robustness.",
                "Extended Data Table 1 | Statistical tests.",
                "Supplementary Fig. 3 | Additional micrographs.",
                "Supplementary Table 1 | Alloy compositions.",
                "Supplemental Figure 4. Ridge probability maps.",
            ]
        )

        self.assertEqual(
            ids(inventory),
            {
                "figures": ["Figure 1"],
                "tables": ["Table 1"],
                "extended_data": [
                    "Extended Data Figure 1",
                    "Extended Data Figure 2",
                    "Extended Data Figure 10",
                    "Extended Data Table 1",
                ],
                "supplementary": [
                    "Supplementary Figure 3",
                    "Supplementary Figure 4",
                    "Supplementary Table 1",
                ],
            },
        )
        # A main item and the Extended Data item with the same number stay apart.
        self.assertEqual(inventory["figures"][0]["caption"], "Boundary-aware pretraining.")
        self.assertEqual(inventory["extended_data"][0]["caption"], "Masking schedule.")
        self.assertEqual(inventory["extended_data"][3]["caption"], "Statistical tests.")

    def test_s_numbered_items_are_supplementary(self) -> None:
        inventory = page_inventory(
            [
                "Fig. S1. Additional micrographs.",
                "Table S1: Hyperparameters.",
                "Supplementary Figure S2 | Ridge probability maps.",
            ]
        )

        self.assertEqual(
            ids(inventory),
            {
                **NO_ITEMS,
                "supplementary": ["Figure S1", "Supplementary Figure S2", "Table S1"],
            },
        )

    def test_panel_letter_stays_in_the_label(self) -> None:
        inventory = page_inventory(["Figure 2a: Annotation budget.", "Fig. 2b | Duplex steels."])

        self.assertEqual(ids(inventory), {**NO_ITEMS, "figures": ["Figure 2a", "Figure 2b"]})

    def test_caption_runs_on_until_the_next_caption(self) -> None:
        inventory = page_inventory(
            [
                "Fig. 1 | Boundary-aware pretraining. a, Micrographs are masked along",
                "predicted ridges.",
                "Fig. 2. Annotation budget.",
                "Extended Data Fig. 1 | Masking schedule.",
            ]
        )

        self.assertEqual(
            inventory["figures"],
            [
                item(
                    "Figure 1",
                    "Boundary-aware pretraining. a, Micrographs are masked along predicted ridges.",
                ),
                item("Figure 2", "Annotation budget."),
            ],
        )
        self.assertEqual(
            inventory["extended_data"], [item("Extended Data Figure 1", "Masking schedule.")]
        )

    def test_in_text_mentions_are_not_captions(self) -> None:
        inventory = page_inventory(
            [
                "Micrographs are masked along predicted ridges, as shown in Fig. 1 | left and",
                "in (Fig. 1a). The trend also holds in Table 2: see the last row. Panel b of",
                "Fig. 1 shows the reconstruction error, and the annotation budget is in",
                "Fig. 2a, right. The duplex steels are the exception (see the inset of",
                "Fig. 2b) and are discussed with",
                "Figs. 3 and 4. Robustness is covered in",
                f"Fig. 3a{EN_DASH}c and in",
                f"Fig. 4{EN_DASH}6, while the alloys are listed in",
                "Table 2, the tests in",
                "Tables 3 and 4, and the appendix numbering in",
                "Table 1.2 and",
                "Fig. 5-7 of the earlier study.",
                "Fig. 1 | Boundary-aware pretraining.",
            ]
        )

        self.assertEqual(ids(inventory), {**NO_ITEMS, "figures": ["Figure 1"]})
        self.assertEqual(inventory["figures"][0]["caption"], "Boundary-aware pretraining.")

    def test_panel_mention_that_ends_a_sentence_is_not_a_caption(self) -> None:
        inventory = page_inventory(
            [
                "The masks follow the predicted ridges, as shown in",
                "Fig. 1b. The reconstruction error grows with the distance to the ridge in",
                f"Fig. 1c {EM_DASH} the steepest of the three curves.",
                "Fig. 1 | Boundary-aware pretraining.",
            ]
        )

        self.assertEqual(ids(inventory), {**NO_ITEMS, "figures": ["Figure 1"]})

    def test_wrapped_sentence_never_replaces_a_colon_or_pipe_caption(self) -> None:
        mention = [
            "The annotation budget falls fourfold, the central result summarised in",
            "Fig. 2. The gain holds for every alloy family that we tested.",
        ]
        for style, caption in {"pipe": "Fig. 2 | ", "colon": "Figure 2: "}.items():
            orders = {
                "mention first": ((mention, [caption + "Annotation budget."]), 2),
                "caption first": (([caption + "Annotation budget."], mention), 1),
            }
            for order, (pages, caption_page) in orders.items():
                with self.subTest(style=style, order=order):
                    inventory = page_inventory(*pages)

                    self.assertEqual(
                        inventory["figures"], [item("Figure 2", "Annotation budget.", caption_page)]
                    )

    def test_first_caption_of_an_id_is_kept(self) -> None:
        inventory = page_inventory(
            ["Table 1 | Segmentation accuracy."], ["Table 1 | (continued)", "Table 1: Again."]
        )

        self.assertEqual(inventory["tables"], [item("Table 1", "Segmentation accuracy.")])

    def test_series_split_across_lines_is_not_a_main_item(self) -> None:
        inventory = page_inventory(
            [
                "Fig. 1 | Boundary-aware pretraining.",
                "Details of the statistical tests are given in Extended Data",
                "Fig. 4. The alloy compositions are listed in Supplementary",
                "Table 2. Both follow the reporting guidelines.",
            ]
        )

        self.assertEqual(ids(inventory), {**NO_ITEMS, "figures": ["Figure 1"]})

    def test_reference_list_entries_are_not_captions(self) -> None:
        inventory = page_inventory(
            [
                "References",
                "1. Doe, J. et al. Figure 1: how readers parse captions. J. Vis. 12, 34 (2020).",
                "2. Roe, R. & Poe, E. Table 2 | a pipe in a title. Nat. Methods 18, 1-9 (2021).",
                "3. Poe, E. Fig. 2. In Atlas of Grain Boundaries 12-18 (Fictional Press, 2018).",
                "4. Moe, M. Imaging of grain boundaries. Sci. Rep. 9, 12345 (2019); see their",
                "Fig. 3 and the acquisition settings in their",
                "Table 4, both reproduced with permission.",
                "5. Loe, L. Figshare https://doi.org/10.6084/m9.figshare.0000000 (2022).",
                "Extended Data Fig. 1 | Masking schedule.",
            ]
        )

        self.assertEqual(
            ids(inventory), {**NO_ITEMS, "extended_data": ["Extended Data Figure 1"]}
        )

    def test_supplementary_items_alone_are_not_an_empty_inventory(self) -> None:
        text = "Supplementary Fig. 1 | Additional micrographs of every alloy family."
        bundle = {
            "source_type": "pdf",
            "page_count": 1,
            "pages": [{"pdf_page": 1, "text": text, "character_count": len(text)}],
            "metadata": {"title": "Supplementary Information"},
            "evidence_inventory": page_inventory([text]),
        }

        self.assertEqual(PREPARE.validate_bundle(bundle)["warnings"], [])


class SourceMapCaptionTests(unittest.TestCase):
    """Captions in a nature-reader source map, whose blocks are typed."""

    def test_reader_caption_blocks_are_inventoried(self) -> None:
        bundle = source_map_bundle(
            [
                reader_block("S001", 1, "paragraph", "The budget falls fourfold (Fig. 1a; Table 1)"),
                reader_block("C001", 2, "caption", "Fig. 1 | Pretraining. a, Masks. b, Error."),
                reader_block("C002", 2, "caption", "Table 1 | Segmentation accuracy."),
                reader_block("C003", 3, "caption", "Fig. 2. Annotation budget."),
                reader_block("C004", 5, "caption", "Extended Data Fig. 1 | Masking schedule."),
                reader_block("C005", 5, "caption", "Extended Data Table 1 | Statistical tests."),
                reader_block("C006", 6, "caption", "Supplementary Fig. 3 | More micrographs."),
                reader_block("C007", 6, "caption", "Supplementary Table 1 | Alloy compositions."),
            ]
        )
        inventory = bundle["evidence_inventory"]

        self.assertEqual(
            inventory["figures"],
            [
                item("Figure 1", "Pretraining. a, Masks. b, Error.", 2),
                item("Figure 2", "Annotation budget.", 3),
            ],
        )
        self.assertEqual(inventory["tables"], [item("Table 1", "Segmentation accuracy.", 2)])
        self.assertEqual(
            inventory["extended_data"],
            [
                item("Extended Data Figure 1", "Masking schedule.", 5),
                item("Extended Data Table 1", "Statistical tests.", 5),
            ],
        )
        self.assertEqual(
            inventory["supplementary"],
            [
                item("Supplementary Figure 3", "More micrographs.", 6),
                item("Supplementary Table 1", "Alloy compositions.", 6),
            ],
        )
        self.assertNotIn(
            "no figures, tables, or equations were detected", bundle["validation"]["warnings"]
        )

    def test_caption_block_needs_no_separator(self) -> None:
        bundle = source_map_bundle(
            [
                reader_block("S001", 1, "paragraph", "Fig. 2 Robustness is discussed below."),
                reader_block("C001", 1, "caption", "Fig. 3 Robustness to imaging conditions."),
                reader_block("C002", 1, "caption", "Fig. 4a. Imaging conditions for duplex steel."),
                reader_block("C003", None, "caption", "Table 2 Alloy compositions."),
            ]
        )

        self.assertEqual(
            bundle["evidence_inventory"]["figures"],
            [
                item("Figure 3", "Robustness to imaging conditions."),
                item("Figure 4a", "Imaging conditions for duplex steel."),
            ],
        )
        self.assertEqual(
            bundle["evidence_inventory"]["tables"], [item("Table 2", "Alloy compositions.", None)]
        )

    def test_caption_block_replaces_an_uncertain_paragraph_match(self) -> None:
        bundle = source_map_bundle(
            [
                reader_block("S001", 1, "paragraph", "Fig. 2. The gain holds for every alloy."),
                reader_block("C001", 3, "caption", "Fig. 2 Annotation budget."),
            ]
        )

        self.assertEqual(
            bundle["evidence_inventory"]["figures"], [item("Figure 2", "Annotation budget.", 3)]
        )

    def test_table_rows_are_not_captions(self) -> None:
        bundle = source_map_bundle(
            [
                reader_block("C001", 1, "caption", "Fig. 2 | Annotation budget."),
                reader_block(
                    "T001",
                    2,
                    "table",
                    "Table 1 | Statistical tests\nPanel | Test | P value\n"
                    "Fig. 2a | two-sided t-test | 0.003\nTable 2 | not applicable | 1.0",
                ),
                reader_block("T002", 2, "table_row", "Fig. 2b | two-sided t-test | 0.02"),
                reader_block("T003", 2, "table_row", "Fig. 3 | two-sided t-test | 0.4"),
            ]
        )

        self.assertEqual(
            ids(bundle["evidence_inventory"]),
            {**NO_ITEMS, "figures": ["Figure 2"], "tables": ["Table 1"]},
        )

    def test_in_text_mentions_in_paragraph_blocks_are_not_captions(self) -> None:
        bundle = source_map_bundle(
            [
                reader_block(
                    "S001",
                    1,
                    "paragraph",
                    "Micrographs are masked along predicted ridges, as shown in Fig. 1 | left "
                    "(Fig. 1a), and the annotation budget falls fourfold (Fig. 2b; Table 1).",
                ),
                reader_block(
                    "S002",
                    1,
                    "paragraph",
                    "Fig. 2 shows that the gain holds for every alloy family; see Extended Data "
                    "Fig. 1 and Supplementary Table 1.",
                ),
                reader_block("S003", 1, "paragraph", "Fig. 2b) is the exception."),
                reader_block("C001", 2, "caption", "Fig. 1 | Boundary-aware pretraining."),
            ]
        )

        self.assertEqual(
            ids(bundle["evidence_inventory"]), {**NO_ITEMS, "figures": ["Figure 1"]}
        )

    def test_untyped_blocks_follow_the_text_rule(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source-map.json"
            source.write_text(
                json.dumps(
                    {
                        "metadata": {"title": "Older source map"},
                        "blocks": [
                            {"id": "C001", "page": 2, "text": "Fig. 1 | Overview of the method."},
                            {"id": "C002", "text": "Extended Data Table 1 | Statistical tests."},
                            {"id": "S001", "page": 2, "text": "Fig. 2 shows the budget."},
                        ],
                    }
                ),
                encoding="utf-8",
            )
            inventory = PREPARE.prepare_source_map(source)["evidence_inventory"]

        self.assertEqual(inventory["figures"], [item("Figure 1", "Overview of the method.", 2)])
        self.assertEqual(
            inventory["extended_data"], [item("Extended Data Table 1", "Statistical tests.", None)]
        )
        self.assertEqual(inventory["tables"], [])

    def test_cli_reports_the_captions_of_a_reader_source_map(self) -> None:
        blocks = [
            reader_block(
                "S001",
                1,
                "paragraph",
                "With 50 annotated micrographs the network reaches a boundary F1 score of 0.91.",
            ),
            reader_block("C001", 2, "caption", "Fig. 1 | Boundary-aware pretraining."),
            reader_block("C002", 2, "caption", "Table 1 | Segmentation accuracy."),
            reader_block("C003", 3, "caption", "Extended Data Fig. 1 | Masking schedule."),
            reader_block("C004", 3, "caption", "Supplementary Table 1 | Alloy compositions."),
        ]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source_map.json"
            source.write_text(
                json.dumps({"paper": {"title": "Test paper"}, "blocks": blocks}), encoding="utf-8"
            )

            result = subprocess.run(
                [sys.executable, str(SCRIPT_PATH), str(source), "--output", str(root / "out.json")],
                check=False,
                capture_output=True,
                text=True,
            )

        self.assertEqual(result.returncode, 0, result.stderr)
        for line in (
            "Figures: 1",
            "Tables: 1",
            "Extended Data items: 1",
            "Supplementary items: 1",
            "Bundle validation: valid",
        ):
            self.assertIn(line, result.stdout.splitlines())


@unittest.skipUnless(importlib.util.find_spec("fitz"), "PyMuPDF is not installed")
class PdfFileCaptionTests(unittest.TestCase):
    """The same captions read back from the text layer of a real PDF."""

    PAGES = [
        [
            "Results",
            "Micrographs are masked along predicted ridges before reconstruction, as shown in",
            "Fig. 1a, and the masks follow the grain boundaries closely (Fig. 1b). Panel b of",
            "Fig. 1 shows the reconstruction error against the distance to the nearest ridge.",
            "Distance to ridge (px)",
            "Fig. 1 | Boundary-aware pretraining. a, Micrographs are masked along predicted",
            "ridges. b, Reconstruction error against the distance to the nearest ridge.",
            "",
            "The annotation budget falls fourfold, which is the central result summarised in",
            "Fig. 2. The gain holds for every alloy family that we tested, as listed in",
            "Table 1. Details of the statistical tests are given in Extended Data",
            "Table 1, and further micrographs in Supplementary Fig. 3.",
        ],
        [
            "Fig. 2 | Annotation budget.",
            "",
            "Table 1 | Segmentation accuracy on held-out micrographs.",
            "",
            "References",
            "1. Doe, J. et al. Figure 3: how readers parse figure captions. J. Vis. 12, 34 (2020).",
        ],
        [
            "Extended Data Fig. 1 | Masking schedule.",
            "",
            "Extended Data Table 1 | Statistical tests for every comparison.",
            "",
            "Supplementary Fig. 3 | Additional micrographs.",
            "",
            "Supplementary Table 1 | Alloy compositions.",
        ],
    ]

    def test_cli_reports_the_captions_of_a_pdf(self) -> None:
        import fitz

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "paper.pdf"
            output = root / "source_bundle.json"
            document = fitz.open()
            for lines in self.PAGES:
                page = document.new_page()
                for row, line in enumerate(lines):
                    if line:
                        page.insert_text((54, 60 + 13 * row), line, fontsize=9)
            document.save(source)
            document.close()

            result = subprocess.run(
                [sys.executable, str(SCRIPT_PATH), str(source), "--output", str(output)],
                check=False,
                capture_output=True,
                text=True,
            )
            inventory = json.loads(output.read_text(encoding="utf-8"))["evidence_inventory"]

        self.assertEqual(result.returncode, 0, result.stderr)
        for line in (
            "Figures: 2",
            "Tables: 1",
            "Extended Data items: 2",
            "Supplementary items: 2",
        ):
            self.assertIn(line, result.stdout.splitlines())
        self.assertEqual(
            ids(inventory),
            {
                "figures": ["Figure 1", "Figure 2"],
                "tables": ["Table 1"],
                "extended_data": ["Extended Data Figure 1", "Extended Data Table 1"],
                "supplementary": ["Supplementary Figure 3", "Supplementary Table 1"],
            },
        )
        figure_1, figure_2 = inventory["figures"]
        self.assertEqual(figure_1["pdf_page"], 1)
        self.assertTrue(
            figure_1["caption"].startswith(
                "Boundary-aware pretraining. a, Micrographs are masked along predicted "
                "ridges. b, Reconstruction error against the distance to the nearest ridge."
            ),
            figure_1["caption"],
        )
        # The wrapped sentences on page 1 do not stand in for the captions on page 2.
        self.assertEqual((figure_2["caption"], figure_2["pdf_page"]), ("Annotation budget.", 2))
        self.assertEqual(
            (inventory["tables"][0]["caption"], inventory["tables"][0]["pdf_page"]),
            ("Segmentation accuracy on held-out micrographs.", 2),
        )
        self.assertEqual(inventory["extended_data"][0]["pdf_page"], 3)


if __name__ == "__main__":
    unittest.main()
