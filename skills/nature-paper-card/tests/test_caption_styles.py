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
NO_ITEMS = {
    "figures": [],
    "tables": [],
    "extended_data": [],
    "supplementary": [],
    "other_display_items": [],
}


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


def layout(*facts: str):
    """Return the layout of a label line for which the named `facts` hold."""
    return PREPARE.LineLayout(*(name in facts for name in PREPARE.LineLayout._fields))


def laid_out_inventory(*pages: list) -> dict:
    """Inventory PDF pages given as lines, each label line paired with its layout."""
    pages = [[line if isinstance(line, tuple) else (line, None) for line in page] for page in pages]
    return PREPARE.evidence_from_pages(
        [
            {
                "pdf_page": number,
                "printed_page": None,
                "text": "\n".join(text for text, _ in lines),
                "layout": {text: facts for text, facts in lines if facts},
            }
            for number, lines in enumerate(pages, start=1)
        ]
    )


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
                "other_display_items": [],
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

    def test_chapter_and_appendix_numbers_stay_in_the_label(self) -> None:
        inventory = page_inventory(
            [
                "Figure 3.10. Imaging conditions.",
                "Figure 3.4. Ridge probability maps.",
                "Figure A1: Additional micrographs.",
                "Fig. B.2 | Masking ratios.",
                "Table 4.2.1: Imaging conditions.",
                "Table 2.1: Hyperparameters of the pretraining stage.",
                "Table A2. Alloy compositions.",
            ]
        )

        self.assertEqual(
            ids(inventory),
            {
                **NO_ITEMS,
                "figures": ["Figure 3.4", "Figure 3.10", "Figure A1", "Figure B.2"],
                "tables": ["Table 2.1", "Table 4.2.1", "Table A2"],
            },
        )
        self.assertEqual(inventory["figures"][0], item("Figure 3.4", "Ridge probability maps."))
        self.assertEqual(
            inventory["tables"][0], item("Table 2.1", "Hyperparameters of the pretraining stage.")
        )

    def test_roman_numerals_are_kept_and_ordered_by_value(self) -> None:
        inventory = page_inventory(
            [
                "TABLE IX: Imaging conditions.",
                "Table II. Alloy compositions.",
                "TABLE I: Comparison of segmentation accuracy.",
                "Table XIV | Statistical tests.",
                "Table IV. Hyperparameters.",
                "Table V. Masking ratios.",
            ]
        )

        self.assertEqual(
            ids(inventory),
            {
                **NO_ITEMS,
                "tables": ["Table I", "Table II", "Table IV", "Table V", "Table IX", "Table XIV"],
            },
        )
        self.assertEqual(
            inventory["tables"][0], item("Table I", "Comparison of segmentation accuracy.")
        )

    def test_label_without_a_space_opens_a_caption(self) -> None:
        inventory = page_inventory(
            [
                "Fig.1 | Boundary-aware pretraining.",
                "Figure2: Annotation budget.",
                "Table1. Segmentation accuracy.",
                "Fig.S3. Additional micrographs.",
            ]
        )

        self.assertEqual(
            inventory["figures"],
            [item("Figure 1", "Boundary-aware pretraining."), item("Figure 2", "Annotation budget.")],
        )
        self.assertEqual(inventory["tables"], [item("Table 1", "Segmentation accuracy.")])
        self.assertEqual(inventory["supplementary"], [item("Figure S3", "Additional micrographs.")])

    def test_schemes_charts_boxes_and_algorithms_have_their_own_list(self) -> None:
        inventory = page_inventory(
            [
                "Scheme 1. Synthesis of the etchant.",
                "Chart 2: Structures of the inhibitors.",
                "Box 1 | Terms used for grain boundaries.",
                "Algorithm 1: Boundary-aware masking",
                "Supplementary Scheme 3 | Alternative synthesis.",
                "Scheme S1. Synthesis of the precursor.",
            ]
        )

        self.assertEqual(
            ids(inventory),
            {
                **NO_ITEMS,
                "other_display_items": ["Algorithm 1", "Box 1", "Chart 2", "Scheme 1"],
                "supplementary": ["Scheme S1", "Supplementary Scheme 3"],
            },
        )
        self.assertEqual(
            inventory["other_display_items"][1], item("Box 1", "Terms used for grain boundaries.")
        )

    def test_other_display_items_alone_are_not_an_empty_inventory(self) -> None:
        text = "Scheme 1. Synthesis of the etchant from the commercial precursor."
        bundle = {
            "source_type": "pdf",
            "page_count": 1,
            "pages": [{"pdf_page": 1, "text": text, "character_count": len(text)}],
            "metadata": {"title": "Communication"},
            "evidence_inventory": page_inventory([text]),
        }

        self.assertEqual(PREPARE.validate_bundle(bundle)["warnings"], [])

    def test_new_label_forms_in_running_text_are_not_captions(self) -> None:
        inventory = page_inventory(
            [
                "The accuracy is compared in",
                "Table I and the alloys in",
                "Table II, whereas",
                "Tables I and II list the imaging conditions. A sentence can open with",
                "Table In brief, which is no numeral, and neither is",
                "Table IIII. Lower case does not count either, as in",
                "table i. A lower-case letter names a variable, not an appendix, as in",
                "Table t1: the join of",
                "Figure x2. The appendix micrographs are in",
                "Figure A1 shows them, with details in",
                "Fig. 3.4 and in",
                "Table 2.1 lists the hyperparameters. The route is drawn in",
                "Scheme 1 shows the synthesis, and",
                "Box 1 summarises the terms used. The mask is returned by",
                "Algorithm 1 and compared in",
                "Chart 1, right.",
                "Fig. 1 | Boundary-aware pretraining.",
            ]
        )

        self.assertEqual(ids(inventory), {**NO_ITEMS, "figures": ["Figure 1"]})

    def test_section_numbers_are_not_chapter_numbered_labels(self) -> None:
        inventory = page_inventory(
            [
                "The hyperparameters of the pretraining stage are listed in Table",
                "2.1 Methods",
                "The ridge probability maps are shown in Figure",
                "3.4 Results and discussion",
                "Figure 3.4 Results and discussion are kept apart in this chapter.",
            ]
        )

        self.assertEqual(ids(inventory), NO_ITEMS)

    def test_reference_entries_with_new_labels_are_not_captions(self) -> None:
        inventory = page_inventory(
            [
                "References",
                "12. Doe, J. Table II. In Handbook of Grain Boundaries 12-18 (Fictional Press, 2018).",
                "[7] Roe, R. Box 1: a history of text boxes. J. Hist. 3, 1-9 (2001).",
                "13. Poe, E. Scheme 1. Org. Lett. 9, 100 (2019); the route follows",
                "Scheme 2 of ref. 14 and",
                "Chart 3 in ref. 15.",
                "Box, G. E. P. & Cox, D. R. An analysis of transformations. J. R. Stat. Soc. B 26 (1964).",
                "14. Loe, L. Algorithm 3: masked autoencoding. Proc. Fict. Conf. 1, 1-9 (2022).",
            ]
        )

        self.assertEqual(ids(inventory), NO_ITEMS)

    def test_pseudo_code_lines_are_not_captions(self) -> None:
        inventory = page_inventory(
            [
                "Algorithm 1: Boundary-aware masking",
                "Input: micrograph x, ridge map r, masking ratio 0.5",
                "Output: masked micrograph, in the notation of Table 1 and",
                "Fig. 2",
                "1: for each pixel i of x do",
                "2:   if r_i > 0.5 then mask x_i   // see Fig. 3: left",
                "3: end for",
                "4: return x, as Algorithm 2 expects",
                "Algorithm 2 (continued)",
                "5: Table 1 | row 3 holds the ratio",
            ]
        )

        self.assertEqual(ids(inventory), {**NO_ITEMS, "other_display_items": ["Algorithm 1"]})

    def test_next_page_notice_gives_way_to_the_caption(self) -> None:
        notice = "Extended Data Fig. 3 | See next page for caption."
        caption = "Extended Data Fig. 3 | Masking schedule. a, Ridge probability maps."
        expected = item("Extended Data Figure 3", "Masking schedule. a, Ridge probability maps.", 2)
        for order, pages in {"notice first": ([notice], [caption]), "notice last": ([], [caption], [notice])}.items():
            with self.subTest(order=order):
                self.assertEqual(page_inventory(*pages)["extended_data"], [expected])

        # Without the caption, the notice still shows that the item exists.
        self.assertEqual(
            page_inventory([notice])["extended_data"],
            [item("Extended Data Figure 3", "See next page for caption.")],
        )

    def test_spaced_pipes_in_a_pdf_caption_are_not_cell_delimiters(self) -> None:
        inventory = page_inventory(["Fig. 3 | Posterior p(z | x) of the mask | ridge model."])

        self.assertEqual(
            inventory["figures"],
            [item("Figure 3", "Posterior p(z | x) of the mask | ridge model.")],
        )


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

    def test_caption_blocks_take_every_label_form(self) -> None:
        bundle = source_map_bundle(
            [
                reader_block(
                    "S001", 1, "paragraph", "Table I shows the accuracy; see Algorithm 1."
                ),
                reader_block("C001", 1, "caption", "TABLE I Comparison of segmentation accuracy"),
                reader_block("C002", 1, "caption", "Table 2.1 Hyperparameters of the first stage."),
                reader_block("C003", 2, "caption", "Figure A1 Additional micrographs."),
                reader_block("C004", 2, "caption", "Fig.1 Boundary-aware pretraining."),
                reader_block("C005", 3, "caption", "Algorithm 1 Boundary-aware masking"),
                reader_block("C006", 3, "caption", "Scheme 2. Synthesis of the etchant."),
            ]
        )
        inventory = bundle["evidence_inventory"]

        self.assertEqual(
            inventory["figures"],
            [
                item("Figure 1", "Boundary-aware pretraining.", 2),
                item("Figure A1", "Additional micrographs.", 2),
            ],
        )
        self.assertEqual(
            inventory["tables"],
            [
                item("Table I", "Comparison of segmentation accuracy"),
                item("Table 2.1", "Hyperparameters of the first stage."),
            ],
        )
        self.assertEqual(
            inventory["other_display_items"],
            [
                item("Algorithm 1", "Boundary-aware masking", 3),
                item("Scheme 2", "Synthesis of the etchant.", 3),
            ],
        )

    def test_rows_of_an_untyped_table_are_not_captions(self) -> None:
        rows = (
            "Panel | Test | P value\nFig. 2a | two-sided t-test | 0.003\n"
            "Fig. 3 | two-sided t-test | 0.4\nTable 2 | not applicable | 1.0"
        )
        bundle = source_map_bundle(
            [
                {"id": "C001", "page": 1, "text": "Fig. 2 | Annotation budget."},
                {"id": "T001", "page": 2, "text": rows},
                {"id": "T002", "page": 2, "text": "Fig. 4 | two-sided t-test | 0.02"},
                # A typed table can open with such a row too.
                reader_block("T003", 3, "table", "Fig. 5 | two-sided t-test | 0.3\n" + rows),
            ]
        )
        inventory = bundle["evidence_inventory"]

        self.assertEqual(ids(inventory), {**NO_ITEMS, "figures": ["Figure 2"]})
        self.assertEqual(inventory["figures"], [item("Figure 2", "Annotation budget.")])

    def test_caption_block_keeps_the_spaced_pipes_of_its_text(self) -> None:
        bundle = source_map_bundle(
            [reader_block("C001", 1, "caption", "Fig. 3 | Posterior p(z | x) of the mask | model.")]
        )

        self.assertEqual(
            bundle["evidence_inventory"]["figures"],
            [item("Figure 3", "Posterior p(z | x) of the mask | model.")],
        )

    def test_next_page_notice_gives_way_to_the_caption_block(self) -> None:
        bundle = source_map_bundle(
            [
                reader_block(
                    "C001", 3, "caption", "Extended Data Fig. 3 | See next page for caption."
                ),
                reader_block("C002", 4, "caption", "Extended Data Fig. 3 | Masking schedule."),
            ]
        )

        self.assertEqual(
            bundle["evidence_inventory"]["extended_data"],
            [item("Extended Data Figure 3", "Masking schedule.", 4)],
        )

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
            reader_block("C005", 3, "caption", "Box 1 | Terms used for grain boundaries."),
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
            "Other display items: 1",
            "Bundle validation: valid",
        ):
            self.assertIn(line, result.stdout.splitlines())


class PdfLayoutRuleTests(unittest.TestCase):
    """What the layout of a PDF line settles where its text leaves a doubt."""

    def test_label_under_a_wrapped_sentence_is_running_text(self) -> None:
        mentions = [
            "Fig. 2. The gain holds for every alloy family that we tested.",
            "Table 3: PPV = R(1 - b)/(R + 1 - a) for every comparison.",
            "Fig. 4 | left, for the duplex steels.",
            "Table I. I compiled the alloy compositions by hand.",
            "Algorithm 1. The mask is then refined once more.",
        ]

        inventory = laid_out_inventory([(line, layout("wrapped")) for line in mentions])

        self.assertEqual(ids(inventory), NO_ITEMS)
        # Where nothing is known about the layout, the text alone has to decide.
        self.assertEqual(
            ids(page_inventory(mentions)),
            {
                **NO_ITEMS,
                "figures": ["Figure 2", "Figure 4"],
                "tables": ["Table I", "Table 3"],
                "other_display_items": ["Algorithm 1"],
            },
        )

    def test_typeset_period_caption_replaces_an_earlier_mention(self) -> None:
        # At the top of a column the mention opens a text block, as a caption does.
        inventory = laid_out_inventory(
            [("Fig. 2. The gain holds for every alloy family.", layout("opens_block"))],
            [("Fig. 2. Annotation budget.", layout("opens_block", "restyled", "bold"))],
        )

        self.assertEqual(inventory["figures"], [item("Figure 2", "Annotation budget.", 2)])

    def test_typeset_period_caption_is_kept_before_a_later_colon_mention(self) -> None:
        inventory = laid_out_inventory(
            [("Table 3. Research findings.", layout("opens_block", "resized"))],
            [("Table 3: see the last row.", layout())],
        )

        self.assertEqual(inventory["tables"], [item("Table 3", "Research findings.")])

    def test_caption_without_a_separator_is_told_by_its_typesetting(self) -> None:
        bold_label = layout("opens_block", "restyled", "resized", "bold")
        inventory = laid_out_inventory(
            [
                ("Fig. 1 Boundary-aware pretraining of the encoder", bold_label),
                ("Fig. 21 t-SNE of the ridge features", layout("opens_block", "resized")),
                ("Table 1 Segmentation accuracy", layout("opens_block", "restyled", "bold")),
                ("Algorithm 2 Ridge-guided masking", layout("opens_block", "restyled", "bold")),
            ]
        )

        self.assertEqual(
            inventory["figures"],
            [
                item("Figure 1", "Boundary-aware pretraining of the encoder"),
                item("Figure 21", "t-SNE of the ridge features"),
            ],
        )
        self.assertEqual(inventory["tables"], [item("Table 1", "Segmentation accuracy")])
        self.assertEqual(
            inventory["other_display_items"], [item("Algorithm 2", "Ridge-guided masking")]
        )

    def test_label_without_a_separator_is_running_text_unless_typeset_as_a_caption(self) -> None:
        bold_label = layout("opens_block", "restyled", "resized", "bold")
        inventory = laid_out_inventory(
            [
                # A paragraph opens with a mention, in body type or in bold.
                ("Fig. 2 shows that the gain holds for every alloy family.", layout("opens_block")),
                ("Figure 3 shows the masking schedule.", layout("opens_block", "restyled", "bold")),
                # A bold mention inside a paragraph, and one panel of a figure.
                ("Fig. 4 Robustness is discussed below.", layout("restyled", "bold")),
                ("Fig. 5a Micrographs of the ferritic steel", bold_label),
                "Table 6 Alloy compositions",
            ]
        )

        self.assertEqual(ids(inventory), NO_ITEMS)

    def test_label_alone_on_its_line_takes_the_title_below_it(self) -> None:
        inventory = laid_out_inventory(
            [
                ("TABLE I", layout("opens_block", "resized")),
                "COMPARISON OF SEGMENTATION ACCURACY",
                ("Table 2", layout("opens_block", "restyled", "bold")),
                "Alloy compositions",
                ("Fig. 6.", layout("opens_block", "resized")),
                "An illustration of the visual residual.",
            ]
        )

        self.assertEqual(
            inventory["tables"],
            [
                item("Table I", "COMPARISON OF SEGMENTATION ACCURACY"),
                item("Table 2", "Alloy compositions"),
            ],
        )
        self.assertEqual(
            inventory["figures"], [item("Figure 6", "An illustration of the visual residual.")]
        )

    def test_table_cell_that_holds_a_label_is_not_a_caption(self) -> None:
        inventory = laid_out_inventory(
            [
                ("Fig. 2", layout("opens_block", "resized")),
                "two-sided t-test",
                ("Table 3", layout("opens_block", "restyled", "resized")),
                "not applicable",
            ]
        )

        self.assertEqual(ids(inventory), NO_ITEMS)

    def test_panel_lettered_period_caption_needs_caption_typesetting(self) -> None:
        caption = "Table 2a. Accuracy on ferritic steels."
        typeset = laid_out_inventory([(caption, layout("opens_block", "restyled", "bold"))])
        plain = laid_out_inventory([(caption, layout("opens_block"))])

        self.assertEqual(typeset["tables"], [item("Table 2a", "Accuracy on ferritic steels.")])
        self.assertEqual(ids(plain), NO_ITEMS)

    def test_typesetting_does_not_file_a_split_series_label_as_a_main_item(self) -> None:
        inventory = laid_out_inventory(
            [
                "Details of the statistical tests are given in Extended Data",
                ("Fig. 4. Statistical tests.", layout("opens_block", "restyled", "bold")),
            ]
        )

        self.assertEqual(ids(inventory), NO_ITEMS)


BODY, BOLD, SMALL, SMALL_BOLD = ("helv", 10), ("hebo", 10), ("helv", 8), ("hebo", 8)
PARAGRAPH = [
    "Micrographs are masked along predicted ridges before the reconstruction step,",
    "and the network is then trained to restore the masked pixels from their context.",
    "The pretraining objective weights the reconstruction error of each masked pixel",
    "by its distance to the nearest predicted ridge, which keeps the boundaries sharp.",
]


def write_pdf(path: Path, pages: list[list[list]]) -> None:
    """Write pages of text blocks, each a list of lines with a blank row below it.

    A line is a string in body type or a list of (text, type) runs. A run that
    names an x position as its third item starts there, not at the left margin.
    """
    import fitz

    fonts = {name: fitz.Font(name) for name in ("helv", "hebo")}
    document = fitz.open()
    for blocks in pages:
        page = document.new_page()
        writer = fitz.TextWriter(page.rect)
        y = 72.0
        for block in blocks:
            for line in block:
                x = 72.0
                for text, (font, size), *start in [(line, BODY)] if isinstance(line, str) else line:
                    x = start[0] if start else x
                    writer.append((x, y), text, font=fonts[font], fontsize=size)
                    x += fonts[font].text_length(text, fontsize=size)
                y += 12
            y += 14
        writer.write_text(page)
    document.save(path)
    document.close()


def pdf_inventory(pages: list[list[list]]) -> dict:
    """Return the inventory the script reads from a PDF of `pages`."""
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "paper.pdf"
        output = Path(directory) / "source_bundle.json"
        write_pdf(source, pages)
        result = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), str(source), "--output", str(output)],
            check=False,
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, result.stderr
        return json.loads(output.read_text(encoding="utf-8"))["evidence_inventory"]


def pdf_label_layouts(pages: list[list[list]]) -> list[dict]:
    """Return the layout the script reads for the label lines of each page."""
    import fitz

    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "paper.pdf"
        write_pdf(source, pages)
        with fitz.open(source) as document:
            return PREPARE.label_layouts(document, fitz.TEXTFLAGS_TEXT)


@unittest.skipUnless(importlib.util.find_spec("fitz"), "PyMuPDF is not installed")
class PdfLayoutFileTests(unittest.TestCase):
    """Captions told from running text by the layout of a real PDF."""

    def test_wrapped_mentions_do_not_stand_in_for_captions(self) -> None:
        inventory = pdf_inventory(
            [
                [
                    ["Results"],
                    [
                        "Micrographs are masked along predicted ridges before the reconstruction step.",
                        "The annotation budget falls fourfold, the central result that is summarised in",
                        "Fig. 2. The gain holds for every alloy family that we tested, and the accuracy",
                        "on the held-out micrographs of the duplex steels is the one that is listed in",
                        "Table 3. Both follow the reporting guidelines. With equal power the table is in",
                        "Table 4: PPV = R(1 - b)/(R + 1 - a) for every comparison, and the scores are in",
                        "Table 5. The remaining alloys are left to future work.",
                    ],
                ],
                [
                    # Captions with a bold label in small type, and one in body type.
                    [[("Fig. 2.", SMALL_BOLD), (" Annotation budget against boundary F1.", SMALL)]],
                    ["Table 3. Alloy compositions of the steels."],
                    [[("Table 4.", SMALL_BOLD), (" Research findings and true relationships.", SMALL)]],
                ],
            ]
        )

        self.assertEqual(
            inventory["figures"], [item("Figure 2", "Annotation budget against boundary F1.", 2)]
        )
        # Table 5 has no caption in the text layer, so only its mention could be listed.
        self.assertEqual(
            inventory["tables"],
            [
                item("Table 3", "Alloy compositions of the steels.", 2),
                item("Table 4", "Research findings and true relationships.", 2),
            ],
        )

    def test_captions_are_told_by_their_typesetting(self) -> None:
        inventory = pdf_inventory(
            [
                [
                    PARAGRAPH,
                    # Running text and a table cell that open a text block with a label.
                    ["Fig. 3 shows the reconstruction error against the distance to the ridge."],
                    [[("Figure 5", BOLD), (" shows the masking schedule for the duplex steels.", BODY)]],
                    [[("Fig. 4", SMALL)], [("two-sided t-test", SMALL)]],
                    [[("Fig. 6a", SMALL_BOLD), (" Micrographs of the ferritic steel", SMALL)]],
                    # Captions whose label has a panel letter, no separator or no title beside it.
                    [[("Table 2a.", SMALL_BOLD), (" Accuracy on ferritic steels.", SMALL)]],
                    [[("Fig. 1", SMALL_BOLD), (" Boundary-aware pretraining of the encoder", SMALL)]],
                    [[("Table 1 Segmentation accuracy on held-out micrographs", SMALL_BOLD)]],
                    [[("TABLE III", SMALL)], [("COMPARISON OF IMAGING CONDITIONS", SMALL)]],
                    [[("Algorithm 2", BOLD), (" Ridge-guided masking", BODY)]],
                ]
            ]
        )

        self.assertEqual(
            inventory["figures"], [item("Figure 1", "Boundary-aware pretraining of the encoder")]
        )
        self.assertEqual(
            inventory["tables"],
            [
                item("Table 1", "Segmentation accuracy on held-out micrographs"),
                item("Table 2a", "Accuracy on ferritic steels."),
                item("Table III", "COMPARISON OF IMAGING CONDITIONS"),
            ],
        )
        self.assertEqual(
            inventory["other_display_items"], [item("Algorithm 2", "Ridge-guided masking")]
        )

    def test_caption_below_other_text_of_its_block_is_kept(self) -> None:
        captions = [
            "Fig. 1. Reconstruction error against the distance to the nearest ridge.",
            "Figure 3: Results.",
            "Figure 4: Annotation budget.",
            "Figure 5: Micrographs of the three alloy families.",
        ]
        pages = [
            [
                PARAGRAPH,
                # Above the caption: a short axis label, a wide subcaption that
                # is not aligned with it, a wide line that ends its sentence,
                # and a wide line in another size.
                [[("Distance to ridge (px)", SMALL)], [(captions[0], SMALL)]],
                [
                    [("(c) Ground truth segmentation of the duplex steel", SMALL, 150.0)],
                    [(captions[1], SMALL)],
                ],
                [
                    "The annotation budget of every alloy family is given in the figure below.",
                    captions[2],
                ],
                [
                    "Ferritic steel (left), duplex steel (centre) and austenitic steel (right) after the",
                    [(captions[3], SMALL)],
                ],
            ]
        ]

        self.assertEqual(
            ids(pdf_inventory(pages)),
            {**NO_ITEMS, "figures": ["Figure 1", "Figure 3", "Figure 4", "Figure 5"]},
        )
        # None of them opens its text block, so only the line above could reject it.
        layouts = pdf_label_layouts(pages)[0]
        for caption in captions:
            with self.subTest(caption=caption):
                self.assertFalse(layouts[caption].opens_block)
                self.assertFalse(layouts[caption].wrapped)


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
                "other_display_items": [],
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
