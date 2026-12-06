"""The language tag written on the text of a rebuilt deck.

PowerPoint reads the tag for proofing and for the glyph forms of quotes and dashes. A deck rebuilt
by this fork holds English text, so the default tag is en-US.
"""
from __future__ import annotations

import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for folder in (ROOT / "cli/image2ppt/runtime", ROOT / "scripts"):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))

from build_pptx_from_manifest import notes_slide_xml, text_box_xml  # noqa: E402
from postprocess_manifest_arrows import add_run, install_shape_text, qname  # noqa: E402

DRAWING = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def language_tags(element: ET.Element) -> set[str]:
    return {node.get("lang") for node in element.iter() if node.get("lang") is not None}


class TextLanguageTests(unittest.TestCase):
    def test_a_text_box_is_tagged_as_english(self) -> None:
        xml = text_box_xml(1, {"text": "Grain boundaries limit transport.", "left": 1, "top": 1, "width": 4})
        self.assertIn('lang="en-US"', xml)
        self.assertNotIn("zh-CN", xml)

    def test_a_text_box_with_runs_and_paragraphs_is_tagged_as_english(self) -> None:
        item = {
            "left": 1,
            "top": 1,
            "width": 4,
            "paragraphs": [{"runs": [{"text": "Bold", "bold": True}, {"text": " and plain"}]}, "Second line"],
        }
        xml = text_box_xml(2, item)
        self.assertEqual(xml.count('lang="en-US"'), 5)  # three runs and two paragraph ends
        self.assertNotIn("zh-CN", xml)

    def test_speaker_notes_are_tagged_as_english(self) -> None:
        for notes in ("First note\nSecond note", ""):
            with self.subTest(notes=notes):
                xml = notes_slide_xml(notes)
                self.assertIn('lang="en-US"', xml)
                self.assertNotIn("zh-CN", xml)

    def test_an_arrow_label_is_tagged_as_english_by_default(self) -> None:
        shape = ET.Element(qname("p", "sp"))
        install_shape_text(shape, {"text": "step 1\nstep 2"})
        self.assertEqual(language_tags(shape), {"en-US"})

    def test_an_arrow_label_keeps_a_language_the_manifest_names(self) -> None:
        paragraph = ET.Element(f"{DRAWING}p")
        add_run(paragraph, "Schritt 1", {"lang": "de-DE"})
        self.assertEqual(language_tags(paragraph), {"de-DE"})


if __name__ == "__main__":
    unittest.main()
