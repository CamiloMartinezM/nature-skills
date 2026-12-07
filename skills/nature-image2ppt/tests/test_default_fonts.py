"""The typeface a rebuilt deck uses when the manifest names none, and the font of its preview.

A deck rebuilt by this fork holds English text. The default typeface is Arial: Windows and macOS
ship it, and LibreOffice draws it with the metric-compatible Liberation Sans. The former default,
PingFang SC, exists on macOS alone; PowerPoint on Windows drew it as Calibri, 12 to 20 per cent
narrower than the preview showed.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
for folder in (ROOT / "cli/image2ppt/runtime", ROOT / "scripts"):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))

import build_pptx_from_manifest as builder  # noqa: E402
import postprocess_manifest_arrows as arrows  # noqa: E402
import runtime_env  # noqa: E402

DRAWING = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
# Faces of the Chinese user interface fonts that were the defaults before.
CJK_FACES = {"PingFang SC", "Microsoft YaHei", "SimSun", "SimHei", "STHeiti"}
CJK_TEXT = chr(0x4E2D) + chr(0x6587)  # two CJK ideographs
DEGREE_CELSIUS = chr(0x2103)  # one character; Arial has no glyph for it


def typefaces(xml: str) -> set[str]:
    root = ET.fromstring(f'<root xmlns:a="{DRAWING[1:-1]}" xmlns:p="urn:p">{xml}</root>')
    return {node.get("typeface") for node in root.iter() if node.get("typeface") is not None}


def manifest(text_boxes: list[dict]) -> dict:
    return {
        "source": {"width_px": 400, "height_px": 200},
        "slide": {"width": 4, "height": 2, "background": "#ffffff"},
        "content_box": {"left": 0, "top": 0, "width": 4, "height": 2},
        "preview_scale": 100,
        "text_boxes": text_boxes,
    }


class DeckTypefaceTests(unittest.TestCase):
    def test_a_text_box_without_a_font_is_set_in_arial(self) -> None:
        xml = builder.text_box_xml(1, {"text": "Grain size", "left": 1, "top": 1, "width": 2})
        self.assertEqual(typefaces(xml), {"Arial"})

    def test_runs_and_paragraphs_without_a_font_are_set_in_arial(self) -> None:
        item = {"left": 1, "top": 1, "width": 2, "paragraphs": [{"runs": [{"text": "a", "bold": True}]}, "b"]}
        self.assertEqual(typefaces(builder.text_box_xml(2, item)), {"Arial"})

    def test_an_empty_font_falls_back_to_the_default(self) -> None:
        item = {"text": "x", "font": "", "left": 1, "top": 1, "width": 2, "runs": [{"text": "x", "font": None}]}
        self.assertEqual(typefaces(builder.text_box_xml(3, item)), {"Arial"})

    def test_a_font_named_in_the_manifest_is_kept(self) -> None:
        item = {"text": "x", "font": "Georgia", "left": 1, "top": 1, "width": 2}
        self.assertEqual(typefaces(builder.text_box_xml(4, item)), {"Georgia"})
        runs = {"font": "Georgia", "left": 1, "top": 1, "width": 2, "runs": [{"text": "a"}, {"text": "b", "font": "Consolas"}]}
        self.assertEqual(typefaces(builder.text_box_xml(5, runs)), {"Georgia", "Consolas"})

    def test_the_theme_fonts_of_a_deck_are_the_default_typeface(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            deck = Path(directory) / "page.pptx"
            builder.write_pptx(manifest([{"text": "x", "box_px": [10, 10, 100, 40]}]), deck, Path(directory) / "manifest.json")
            with zipfile.ZipFile(deck) as archive:
                theme = ET.fromstring(archive.read("ppt/theme/theme1.xml"))
        latin = {node.get("typeface") for node in theme.iter(f"{DRAWING}latin")}
        self.assertEqual(latin, {builder.DEFAULT_FONT})
        named = {node.get("typeface") for node in theme.iter() if node.get("typeface")}
        self.assertFalse(named & CJK_FACES, named)
        self.assertEqual(theme.find(f".//{DRAWING}fontScheme").get("name"), builder.DEFAULT_FONT)

    def test_an_arrow_label_without_a_font_is_set_in_the_same_typeface(self) -> None:
        shape = ET.Element(arrows.qname("p", "sp"))
        arrows.install_shape_text(shape, {"text": "Next stage"})
        faces = {node.get("typeface") for node in shape.iter() if node.get("typeface") is not None}
        self.assertEqual(faces, {builder.DEFAULT_FONT})
        self.assertEqual(arrows.DEFAULT_TEXT_FONT, builder.DEFAULT_FONT)

    def test_an_arrow_label_keeps_a_font_the_manifest_names(self) -> None:
        for key in ("font", "font_face"):
            with self.subTest(key=key):
                paragraph = ET.Element(f"{DRAWING}p")
                arrows.add_run(paragraph, "Next stage", {key: "Georgia"})
                self.assertEqual({node.get("typeface") for node in paragraph.iter() if node.get("typeface")}, {"Georgia"})


class PreviewFontTests(unittest.TestCase):
    """The preview is compared with the source image, so it must use the face the deck will show."""

    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        folder = Path(self.directory.name)
        self.latin = str(folder / "latin.ttf")
        self.other = str(folder / "other.ttf")
        self.cjk = str(folder / "cjk.ttc")
        self.system = str(folder / "system.ttf")
        self.unreadable = str(folder / "unreadable.ttf")
        self.preferred = str(folder / "preferred.ttf")
        for path in (self.latin, self.other, self.cjk, self.system, self.unreadable, self.preferred):
            Path(path).write_bytes(b"")
        self.missing = str(folder / "missing.ttf")
        self.fontconfig_calls = 0

    def coverage(self, font_path: str, text: str):
        """Stand-in for the glyph check: Latin fonts have Latin and Greek, the CJK font all but a ligature."""
        characters = builder.visible_characters(text)
        if font_path == self.unreadable:
            return None
        if font_path == self.cjk:
            return sum(char != chr(0xFB01) for char in characters)
        return sum(ord(char) < 0x400 for char in characters)

    def choose(self, preferred, text, latin=None, other=(), cjk=None, system=None):
        latin = [self.missing, self.latin] if latin is None else latin
        cjk = [self.missing, self.cjk] if cjk is None else cjk

        def fontconfig(_family):
            self.fontconfig_calls += 1
            return system

        with mock.patch.object(builder, "LATIN_PREVIEW_FONTS", latin), mock.patch.object(
            builder, "OTHER_LATIN_PREVIEW_FONTS", list(other)
        ), mock.patch.object(builder, "CJK_PREVIEW_FONTS", cjk), mock.patch.object(
            builder, "font_coverage", self.coverage
        ), mock.patch.object(builder, "fontconfig_file", fontconfig):
            return builder.choose_preview_font(preferred, text)

    def test_latin_text_is_drawn_with_a_latin_font(self) -> None:
        self.assertEqual(self.choose(None, "Grain size (" + chr(0xB5) + "m), " + chr(0x394) + "T"), self.latin)
        self.assertEqual(self.choose(None, ""), self.latin)

    def test_text_with_cjk_characters_is_drawn_with_a_font_that_has_them(self) -> None:
        self.assertEqual(self.choose(None, "Fig. 1 " + CJK_TEXT), self.cjk)

    def test_a_symbol_the_latin_font_lacks_sends_the_line_to_a_font_that_has_it(self) -> None:
        self.assertEqual(self.choose(None, "Annealed at 450 " + DEGREE_CELSIUS), self.cjk)

    def test_text_that_several_fonts_can_draw_goes_to_the_first_of_them(self) -> None:
        self.assertEqual(self.choose(None, "e" + chr(0x17F) + "cient"), self.latin)

    def test_text_that_no_font_can_draw_in_full_goes_to_the_font_with_the_most_glyphs(self) -> None:
        # A ligature only the Latin fonts could have, next to ideographs: the CJK font draws more.
        self.assertEqual(self.choose(None, chr(0xFB01) + CJK_TEXT), self.cjk)
        self.assertEqual(self.choose(None, "abc" + chr(0xFB01) + chr(0x4E2D)), self.cjk)

    def test_equal_cover_keeps_the_order_of_the_lists(self) -> None:
        self.assertEqual(self.choose(None, chr(0xFB01)), self.latin)

    def test_a_font_file_named_in_the_manifest_wins(self) -> None:
        self.assertEqual(self.choose(self.preferred, "Grain size"), self.preferred)
        self.assertEqual(self.choose(self.preferred, CJK_TEXT), self.preferred)

    def test_a_named_font_file_that_does_not_exist_is_passed_over(self) -> None:
        self.assertEqual(self.choose(self.missing, "Grain size"), self.latin)

    def test_a_file_pillow_cannot_read_as_a_font_is_passed_over(self) -> None:
        self.assertEqual(self.choose(None, "Grain size", latin=[self.unreadable, self.latin]), self.latin)
        self.assertEqual(self.choose(None, CJK_TEXT, latin=[self.unreadable], cjk=[self.cjk]), self.cjk)
        self.assertIsNone(self.choose(None, "Grain size", latin=[self.unreadable], cjk=[self.unreadable]))

    def test_fontconfig_is_asked_only_when_no_listed_latin_font_is_installed(self) -> None:
        self.assertEqual(self.choose(None, "Grain size", system=self.system), self.latin)
        self.assertEqual(self.fontconfig_calls, 0)
        self.assertEqual(self.choose(None, "Grain size", latin=[self.missing], system=self.system), self.system)
        self.assertEqual(self.fontconfig_calls, 1)

    def test_the_font_fontconfig_gives_comes_before_the_last_resort_font(self) -> None:
        self.assertEqual(
            self.choose(None, "Grain size", latin=[self.missing], other=[self.other], system=self.system), self.system
        )
        self.assertEqual(self.choose(None, "Grain size", latin=[self.missing], other=[self.other]), self.other)

    def test_latin_text_falls_back_to_a_cjk_font_when_no_latin_font_is_installed(self) -> None:
        self.assertEqual(self.choose(None, "Grain size", latin=[self.missing]), self.cjk)

    def test_no_font_file_at_all_gives_none(self) -> None:
        self.assertIsNone(self.choose(None, "Grain size", latin=[self.missing], cjk=[]))

    def test_the_text_may_be_left_out(self) -> None:
        with mock.patch.object(builder, "LATIN_PREVIEW_FONTS", [self.latin]), mock.patch.object(
            builder, "font_coverage", self.coverage
        ):
            self.assertEqual(builder.choose_preview_font(None), self.latin)

    def test_the_preview_chooses_the_font_by_the_text_of_each_box_and_run(self) -> None:
        seen: list[str] = []

        def record(preferred, text=""):
            seen.append(text)
            return None

        boxes = [
            {"text": "Plain label", "box_px": [10, 10, 200, 40], "font_size": 12, "fit_text": False},
            {"runs": [{"text": "T"}, {"text": CJK_TEXT}], "box_px": [10, 60, 200, 40], "font_size": 12, "fit_text": False},
        ]
        with tempfile.TemporaryDirectory() as directory, mock.patch.object(builder, "choose_preview_font", record):
            builder.render_preview(manifest(boxes), Path(directory) / "manifest.json", Path(directory) / "preview.png")
        self.assertIn("Plain label", seen)
        self.assertIn("T", seen)
        self.assertIn(CJK_TEXT, seen)

    def test_the_default_lists_name_no_file_twice_and_start_with_arial(self) -> None:
        fonts = builder.LATIN_PREVIEW_FONTS + builder.OTHER_LATIN_PREVIEW_FONTS + builder.CJK_PREVIEW_FONTS
        self.assertEqual(len(fonts), len(set(fonts)))
        self.assertIn("arial", Path(builder.LATIN_PREVIEW_FONTS[0]).name.lower())


class GlyphCheckTests(unittest.TestCase):
    """The glyph check itself, against real files."""

    def test_a_file_that_is_not_a_font_has_no_cover_to_report(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            not_a_font = Path(directory) / "empty.ttf"
            not_a_font.write_bytes(b"")
            self.assertIsNone(builder.font_coverage(str(not_a_font), "Grain size"))
            self.assertIsNone(builder.font_coverage(str(Path(directory) / "absent.ttf"), "Grain size"))

    def test_white_space_is_not_counted(self) -> None:
        self.assertEqual(builder.visible_characters(" a\tb\n a "), {"a", "b"})
        self.assertEqual(builder.visible_characters(None), set())

    def real_font(self) -> str:
        fonts = builder.LATIN_PREVIEW_FONTS + builder.OTHER_LATIN_PREVIEW_FONTS
        font = next((path for path in fonts if Path(path).is_file()), None)
        if font is None:
            self.skipTest("none of the listed Latin fonts is installed")
        return font

    def test_a_latin_font_covers_an_english_label(self) -> None:
        label = "Grain size, n = 3 (a.u.)"
        self.assertEqual(builder.font_coverage(self.real_font(), label), len(builder.visible_characters(label)))
        self.assertEqual(builder.font_coverage(self.real_font(), ""), 0)

    def test_a_latin_font_does_not_cover_cjk_ideographs(self) -> None:
        self.assertEqual(builder.font_coverage(self.real_font(), CJK_TEXT), 0)
        self.assertEqual(builder.font_coverage(self.real_font(), "Fig " + CJK_TEXT), 3)


class FontconfigTests(unittest.TestCase):
    """Asking fontconfig for a font file must never stop a preview from being drawn."""

    def setUp(self) -> None:
        builder.fontconfig_file.cache_clear()
        self.addCleanup(builder.fontconfig_file.cache_clear)
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.font = Path(self.directory.name) / "LiberationSans-Regular.ttf"
        self.font.write_bytes(b"")

    def ask(self, stdout: bytes = b"", returncode: int = 0, found: bool = True, error: Exception | None = None):
        def run(command, **_options):
            if error is not None:
                raise error
            return subprocess.CompletedProcess(command, returncode, stdout=stdout, stderr=b"")

        with mock.patch.object(builder.shutil, "which", lambda _name: "fc-match" if found else None), mock.patch.object(
            builder.subprocess, "run", run
        ):
            return builder.fontconfig_file("Arial")

    def test_the_file_fontconfig_names_is_returned(self) -> None:
        self.assertEqual(self.ask(str(self.font).encode() + b"\n"), str(self.font))

    def test_no_fontconfig_gives_none(self) -> None:
        self.assertIsNone(self.ask(str(self.font).encode(), found=False))

    def test_a_failed_or_empty_answer_gives_none(self) -> None:
        for stdout, returncode in ((str(self.font).encode(), 1), (b"", 0), (b"   \n", 0)):
            with self.subTest(stdout=stdout, returncode=returncode):
                builder.fontconfig_file.cache_clear()
                self.assertIsNone(self.ask(stdout, returncode))

    def test_a_path_that_is_no_file_gives_none(self) -> None:
        self.assertIsNone(self.ask(self.directory.name.encode()))
        builder.fontconfig_file.cache_clear()
        self.assertIsNone(self.ask(str(self.font).encode() + b".absent"))

    def test_output_that_is_not_a_path_gives_none(self) -> None:
        for stdout in (b"\x81\xfe\xff", b"font\x00name"):
            with self.subTest(stdout=stdout):
                builder.fontconfig_file.cache_clear()
                self.assertIsNone(self.ask(stdout))

    def test_a_fontconfig_that_cannot_run_or_hangs_gives_none(self) -> None:
        for error in (OSError("cannot run"), subprocess.TimeoutExpired("fc-match", 10)):
            with self.subTest(error=type(error).__name__):
                builder.fontconfig_file.cache_clear()
                self.assertIsNone(self.ask(error=error))


class DoctorFontTests(unittest.TestCase):
    def test_the_doctor_looks_for_every_font_file_the_preview_can_use(self) -> None:
        known = {str(path).replace(chr(92), "/") for path in runtime_env.FONT_FILES}
        for font in builder.LATIN_PREVIEW_FONTS + builder.OTHER_LATIN_PREVIEW_FONTS + builder.CJK_PREVIEW_FONTS:
            self.assertIn(font, known)

    def test_a_latin_font_alone_makes_the_fonts_ready(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            font = Path(directory) / "arial.ttf"
            font.write_bytes(b"")
            with mock.patch.object(runtime_env, "FONT_FILES", [font]), mock.patch.object(runtime_env.shutil, "which", lambda _name: None):
                status = runtime_env.font_status()
        self.assertTrue(status["ready"])
        self.assertEqual(status["known_files"], [str(font)])


if __name__ == "__main__":
    unittest.main()
