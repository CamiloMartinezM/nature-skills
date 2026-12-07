"""Regression cases for formatting extracted from actual reference paragraphs."""
from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.shared import Cm, Pt

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "reference_layout.py"
spec = importlib.util.spec_from_file_location("reference_layout", SCRIPT)
reference_layout = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference_layout)


class ReferenceLayoutTests(unittest.TestCase):
    def setUp(self):
        self.doc = Document()
        self.doc.styles["Normal"].font.name = "Times New Roman"
        self.doc.styles["Normal"].font.size = Pt(11)
        self.parent = self.doc.styles.add_style("CustomParent", WD_STYLE_TYPE.PARAGRAPH)
        self.parent.base_style = self.doc.styles["Normal"]
        self.child = self.doc.styles.add_style("CustomChild", WD_STYLE_TYPE.PARAGRAPH)
        self.child.base_style = self.parent
        self.paragraph = self.doc.add_paragraph("Reference body sample.", self.child)
        self.run = self.paragraph.runs[0]

    def extract_body(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reference.docx"
            self.doc.save(path)
            draft = reference_layout.build_reference(
                path, {"Body Text": {"paragraph": 0, "run": 0}}
            )
        # The engine writes the requirements in Chinese: the role name for body text
        # followed by a full-width colon, then the clauses.
        return next(line.split("\uff1a", 1)[1] for line in draft.splitlines()
                    if line.startswith("\u6b63\u6587\uff1a"))

    def build_draft(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reference.docx"
            self.doc.save(path)
            draft = reference_layout.build_reference(
                path, {"Body Text": {"paragraph": 0, "run": 0}}
            )
            inspection = reference_layout.inspect_reference(path)
        return draft, inspection

    def test_the_comments_of_a_draft_are_in_english(self):
        # Only the rule lines keep the engine's own rule words. Every comment (the banner, the
        # source of each mapped sample, the list of points to confirm) is read by a person.
        draft, _ = self.build_draft()
        comments = [line for line in draft.splitlines() if line.startswith("#")]
        self.assertIn("# Source: reference.docx", comments)
        self.assertIn("# Body Text source: reference.docx; paragraph=0; run=0", comments)
        from md_to_word.i18n import t

        self.assertIn(f"# ── {t('extractor.notes_header', 'en')} ──", comments)
        for line in comments:
            # Code points from U+2E80 up are CJK scripts and full-width forms.
            self.assertLess(max(map(ord, line)), 0x2E80, line)

    def test_the_inspection_report_is_in_english(self):
        import json

        _, inspection = self.build_draft()
        text = json.dumps(inspection, ensure_ascii=False)
        self.assertLess(max(map(ord, text)), 0x2E80)

    def comments_of(self, change):
        """Build a draft from the fixture after ``change`` has altered the document."""
        change(self.doc)
        draft, _ = self.build_draft()
        return [line for line in draft.splitlines() if line.startswith("#")], draft

    def assert_english(self, comments):
        for line in comments:
            # Code points from U+2E80 up are CJK scripts and full-width forms.
            self.assertLess(max(map(ord, line)), 0x2E80, line)

    def test_a_note_about_the_table_header_row_is_in_english(self):
        def add_table_with_header_row(doc):
            style = doc.styles.add_style("Table", WD_STYLE_TYPE.TABLE)
            first_row = OxmlElement("w:tblStylePr")
            first_row.set(reference_layout.q("type"), "firstRow")
            properties = OxmlElement("w:rPr")
            properties.append(OxmlElement("w:b"))
            first_row.append(properties)
            style.element.append(first_row)
            doc.add_table(rows=2, cols=2).style = style

        comments, _ = self.comments_of(add_table_with_header_row)
        self.assertTrue(any(line.startswith("# Table Header Row: ") for line in comments), comments)
        self.assert_english(comments)

    def test_the_note_for_a_reference_without_page_setup_is_in_english(self):
        def drop_section_properties(doc):
            body = doc.element.body
            for section in body.findall(reference_layout.q("sectPr")):
                body.remove(section)

        comments, _ = self.comments_of(drop_section_properties)
        self.assertIn("# no sectPr found, so the page setup could not be read", comments)
        self.assert_english(comments)

    def test_the_comment_on_an_unusual_paper_size_is_in_english(self):
        def set_paper(doc):
            doc.sections[0].page_width, doc.sections[0].page_height = Cm(17), Cm(24)

        comments, _ = self.comments_of(set_paper)
        self.assertTrue(any(line.startswith("# Paper: ") and line.endswith("(neither A4 nor Letter)")
                            for line in comments), comments)
        self.assert_english(comments)

    def test_a_note_the_helper_does_not_know_is_replaced_not_passed_on(self):
        unknown = chr(0x65B0) + chr(0x7684) + chr(0x63D0) + chr(0x793A)
        rule = chr(0x6B63) + chr(0x6587) + chr(0xFF1A) + "Times New Roman 11pt"
        lines = ["# " + unknown, "# " + unknown, rule, "", "# ── needs a human check ──", "# " + unknown]
        result = reference_layout.english_comments(lines, Path("reference.docx"))
        self.assertIn(rule, result)
        comments = [line for line in result if line.startswith("#")]
        self.assert_english(comments)
        self.assertEqual(sum("could not be put into English" in line for line in comments), 1)

    def test_only_the_two_banner_lines_are_replaced_at_the_top(self):
        banner = chr(0x8349) + chr(0x7A3F)
        lines = ["# " + banner, "# " + banner, "# kept comment", "Paper: A4"]
        result = reference_layout.english_comments(lines, Path("reference.docx"))
        self.assertEqual(result[:2], ["# Draft read from reference.docx by md-to-word-template; check every line.",
                                      "# Source: reference.docx"])
        self.assertEqual(result[2:], ["# kept comment", "Paper: A4"])

    def assert_emphasis(self, bold, italic):
        clauses = self.extract_body().split()
        # Chinese clauses: bold / not bold, italic / not italic.
        self.assertIn("\u52a0\u7c97" if bold else "\u4e0d\u52a0\u7c97", clauses)
        self.assertIn("\u503e\u659c" if italic else "\u4e0d\u503e\u659c", clauses)

    def test_parent_child_style_toggles(self):
        self.parent.font.bold = self.parent.font.italic = True
        for child_value, expected in [(True, False), (False, True), (None, True)]:
            with self.subTest(child_value=child_value):
                self.child.font.bold = self.child.font.italic = child_value
                self.assert_emphasis(expected, expected)

    def test_paragraph_plus_character_style_toggles(self):
        self.parent.font.bold = self.parent.font.italic = True
        char_parent = self.doc.styles.add_style("CharacterParent", WD_STYLE_TYPE.CHARACTER)
        char_parent.font.bold = True
        char_parent.font.italic = False
        char_child = self.doc.styles.add_style("CharacterChild", WD_STYLE_TYPE.CHARACTER)
        char_child.base_style = char_parent
        char_child.font.bold = False
        char_child.font.italic = True
        self.run.style = char_child
        self.assert_emphasis(False, False)

    def test_direct_run_overrides_are_absolute(self):
        self.parent.font.bold = self.parent.font.italic = True
        for child_value, direct_value in [(True, True), (False, False)]:
            with self.subTest(child_value=child_value, direct_value=direct_value):
                self.child.font.bold = self.child.font.italic = child_value
                self.run.bold = self.run.italic = direct_value
                self.assert_emphasis(direct_value, direct_value)
        for value in ["true", "on", "false", "off"]:
            with self.subTest(direct_xml=value):
                for tag in ["b", "i"]:
                    self.run._r.rPr.find(reference_layout.q(tag)).set(reference_layout.q("val"), value)
                self.assert_emphasis(value in {"true", "on"}, value in {"true", "on"})

    def test_document_defaults_initialize_toggle_state(self):
        defaults = self.doc.styles.element.find(reference_layout.q("docDefaults"))
        rpr = defaults.find(reference_layout.q("rPrDefault")).find(reference_layout.q("rPr"))
        rpr.append(OxmlElement("w:b"))
        self.assert_emphasis(True, False)
        self.parent.font.bold = self.parent.font.italic = True
        self.assert_emphasis(False, True)

    def test_partial_property_inheritance(self):
        self.parent.font.bold = True
        self.parent.font.size = Pt(14)
        self.parent.paragraph_format.line_spacing = 1.5
        self.parent.paragraph_format.space_before = Pt(2)
        self.parent.paragraph_format.space_after = Pt(7)
        self.child.font.name = "Arial"
        self.child.font.bold = False  # A style-level false retains inherited bold.
        self.child.font.italic = True
        self.child.paragraph_format.space_after = Pt(3)
        character = self.doc.styles.add_style("CharacterToggle", WD_STYLE_TYPE.CHARACTER)
        character.font.italic = True
        self.run.style = character
        self.run.font.size = Pt(10.5)
        clauses = self.extract_body().split()
        # Chinese clauses: bold, not italic, line spacing 1.5x, 2 pt before, 3 pt after.
        for value in ["Arial", "10.5pt", "\u52a0\u7c97", "\u4e0d\u503e\u659c", "\u884c\u8ddd1.5\u500d", "\u6bb5\u524d2\u78c5", "\u6bb5\u540e3\u78c5"]:
            self.assertIn(value, clauses)


if __name__ == "__main__":
    unittest.main()
