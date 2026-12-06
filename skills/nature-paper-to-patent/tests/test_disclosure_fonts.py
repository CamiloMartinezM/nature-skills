"""Fonts of the technical disclosure document.

The disclosure is written in English, so its text is set in Latin text faces. A CJK face in the
Latin font slot gives poor Latin glyphs and is absent outside Windows.
"""
from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "disclosure" / "md_to_docx.py"
SPEC = importlib.util.spec_from_file_location("md_to_docx_fonts", SCRIPT)
CONVERTER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CONVERTER)

MARKDOWN = """# Technical Disclosure Document

## 1. Technical field

The method **estimates** battery health from `voltage` curves.

### 1.1 Detail

- first item
- second item

| Quantity | Value |
|---|---|
| Capacity | 2.5 Ah |
"""

CJK_FACES = {"SimSun", "SimHei", "Microsoft YaHei", "PingFang SC", "KaiTi", "FangSong"}


def build_document() -> Document:
    with tempfile.TemporaryDirectory() as directory:
        source = Path(directory) / "disclosure.md"
        output = Path(directory) / "disclosure.docx"
        source.write_text(MARKDOWN, encoding="utf-8")
        code = CONVERTER.main(["--input", str(source), "--output", str(output), "--no-math-render"])
        assert code == 0, code
        return Document(str(output))


def font_slots(document: Document) -> set[str]:
    """Every face named in a Latin or East Asian font slot of the document and its styles."""
    faces: set[str] = set()
    for part in (document.element, document.styles.element):
        for fonts in part.iter(qn("w:rFonts")):
            for slot in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
                if fonts.get(qn(slot)):
                    faces.add(fonts.get(qn(slot)))
    return faces


class DisclosureFontTests(unittest.TestCase):
    def test_no_cjk_face_is_named_in_the_document(self) -> None:
        self.assertEqual(font_slots(build_document()) & CJK_FACES, set())

    def test_body_text_is_set_in_times_new_roman(self) -> None:
        document = build_document()
        self.assertEqual(document.styles["Normal"].font.name, "Times New Roman")
        body = next(p for p in document.paragraphs if p.text.startswith("The method"))
        self.assertEqual({run.font.name for run in body.runs if run.font.name} - {"Consolas"}, {"Times New Roman"})

    def test_top_headings_are_set_in_arial(self) -> None:
        document = build_document()
        heading = next(p for p in document.paragraphs if p.text == "1. Technical field")
        self.assertEqual({run.font.name for run in heading.runs}, {"Arial"})


if __name__ == "__main__":
    unittest.main()
