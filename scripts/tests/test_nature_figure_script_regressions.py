from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "skills/nature-figure/scripts"


def load_module(name: str, filename: str):
    sys.path.insert(0, str(SCRIPTS))
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / filename)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


class PlotTemplatePathTests(unittest.TestCase):
    def test_dotted_prefix_is_not_clipped(self) -> None:
        try:
            module = load_module("plot_templates_regression", "plot_templates.py")
        except ImportError as exc:  # matplotlib/numpy are optional in minimal CI
            self.skipTest(str(exc))
        for prefix in ("Fig.2", "fig2.v3"):
            path = module.with_extension(Path("out") / prefix, ".svg")
            self.assertEqual(path.name, prefix + ".svg")
        self.assertNotEqual(
            module.with_extension(Path("Fig.2"), ".pdf"), module.with_extension(Path("Fig.3"), ".pdf")
        )


class ValidateFigureWidthTests(unittest.TestCase):
    def setUp(self) -> None:
        self.module = load_module("validate_figure_regression", "validate_figure.py")

    def test_figsize_in_millimetres_is_not_scaled_again(self) -> None:
        widths = self.module.candidate_widths_mm("plt.subplots(figsize=(183 / 25.4, 120 / 25.4))", "python")
        self.assertEqual(widths, [183.0])

    def test_figsize_in_inches_is_converted(self) -> None:
        widths = self.module.candidate_widths_mm("figsize=(3.5, 2)", "python")
        self.assertAlmostEqual(widths[0], 88.9)

    def test_r_arrow_assignment_is_detected(self) -> None:
        self.assertEqual(self.module.candidate_widths_mm("width_mm <- 183", "r"), [183.0])

    def test_figsize_scaled_by_a_named_inch_factor(self) -> None:
        source = "MM_TO_IN = 1.0 / 25.4\nfig = plt.figure(figsize=(180.0 * MM_TO_IN, 78.0 * MM_TO_IN))\n"
        self.assertEqual(self.module.candidate_widths_mm(source, "python"), [180.0])

    def test_figsize_divided_by_a_named_constant(self) -> None:
        source = "MM_PER_INCH = 25.4\nWIDTH = 183\nfig, ax = plt.subplots(figsize=(WIDTH / MM_PER_INCH, 2.4))\n"
        self.assertEqual(self.module.candidate_widths_mm(source, "python"), [183.0])

    def test_figsize_in_centimetres_is_converted(self) -> None:
        source = "cm = 1 / 2.54\nfig, ax = plt.subplots(figsize=(18.3 * cm, 9 * cm))\n"
        self.assertEqual(self.module.candidate_widths_mm(source, "python"), [183.0])
        self.assertEqual(self.module.candidate_widths_mm("plt.figure(figsize=(8.9 / 2.54, 3))", "python"), [89.0])

    def test_figsize_given_as_a_named_tuple(self) -> None:
        source = "mm = 1 / 25.4\nsize = (89 * mm, 60 * mm)\nfig = plt.figure(figsize=size)\n"
        self.assertEqual(self.module.candidate_widths_mm(source, "python"), [89.0])

    def test_figsize_with_an_unknown_name_is_not_guessed(self) -> None:
        source = "from layout import MM\nfig = plt.figure(figsize=(183 * MM, 86 * MM))\n"
        self.assertEqual(self.module.candidate_widths_mm(source, "python"), [])

    def test_figsize_with_a_rebound_name_is_not_guessed(self) -> None:
        source = "scale = 1 / 25.4\nscale = 1\nfig = plt.figure(figsize=(183 * scale, 86 * scale))\n"
        self.assertEqual(self.module.candidate_widths_mm(source, "python"), [])

    def test_figsize_widths_keep_source_order(self) -> None:
        source = (
            "MM = 1 / 25.4\n"
            "def panel():\n"
            "    return plt.figure(figsize=(89 * MM, 60 * MM))\n"
            "overview = plt.figure(figsize=(183 * MM, 90 * MM))\n"
        )
        self.assertEqual(self.module.candidate_widths_mm(source, "python"), [89.0, 183.0])

    def test_figsize_parameter_default_is_read(self) -> None:
        source = "def panel(data, figsize=(3.5, 2.6)):\n    return plt.subplots(figsize=figsize)\n"
        widths = self.module.candidate_widths_mm(source, "python")
        self.assertEqual(len(widths), 1)
        self.assertAlmostEqual(widths[0], 88.9)
        keyword_only = "def panel(data, *, figsize=(183 / 25.4, 4)):\n    return plt.subplots(figsize=figsize)\n"
        self.assertEqual(self.module.candidate_widths_mm(keyword_only, "python"), [183.0])

    def test_named_millimetre_width_passes_the_dimension_check(self) -> None:
        source = "MM_TO_IN = 1.0 / 25.4\nfig = plt.figure(figsize=(180.0 * MM_TO_IN, 78.0 * MM_TO_IN))\n"
        result = self.module.check_dimensions(source, "python")
        self.assertEqual(result.level, "PASS")
        self.assertIn("180.0 mm", result.message)


class BackendConfigTests(unittest.TestCase):
    def test_non_string_backend_is_treated_as_unset(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / "config.json"
            config.write_text(json.dumps({"backend": ["r"]}), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / "nature_figure_backend.py"), "get"],
                capture_output=True,
                text=True,
                env={**os.environ, "NATURE_FIGURE_CONFIG": str(config)},
            )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertNotIn("Traceback", result.stderr)


class PanelAlignmentInputTests(unittest.TestCase):
    def test_non_object_layout_is_not_auditable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            layout = Path(tmp) / "layout.json"
            layout.write_text("[]", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / "audit_panel_alignment.py"), str(layout)],
                capture_output=True,
                text=True,
            )
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
