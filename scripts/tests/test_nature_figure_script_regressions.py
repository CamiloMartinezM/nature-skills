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


class ValidateFigureLegendTests(unittest.TestCase):
    def setUp(self) -> None:
        self.module = load_module("validate_figure_legend", "validate_figure.py")

    def level(self, label: str) -> str:
        source = f"ax.plot(x, y, label={label!r})\nax.legend()\n"
        return self.module.check_legend_label_case(source, "python").level

    def test_a_label_that_opens_with_a_lowercase_word_is_flagged(self) -> None:
        for label in ("train loss", "model prediction", "+ semantic guidance", "in vivo", "mean of five seeds"):
            with self.subTest(label=label):
                self.assertEqual(self.level(label), "WARN")

    def test_a_capitalised_label_passes(self) -> None:
        for label in ("Train loss", "+ Semantic guidance", "DFT reference", "MACE (this work)"):
            with self.subTest(label=label):
                self.assertEqual(self.level(label), "PASS")

    def test_a_mathematical_label_is_not_flagged(self) -> None:
        for label in ("y = x", "$y = x$", "n = 300", "p < 0.01", "x", "k = 5 neighbours", "$\\alpha$ = 0.1"):
            with self.subTest(label=label):
                self.assertEqual(self.level(label), "PASS")

    def test_a_name_with_its_own_capitalisation_is_not_flagged(self) -> None:
        for label in ("t-SNE", "mRNA level", "pH 7.4", "k-means", "scikit-learn", "eV per atom", "iPSC-derived", "qPCR"):
            with self.subTest(label=label):
                self.assertEqual(self.level(label), "PASS")


    def test_ordinary_words_joined_by_a_hyphen_slash_or_apostrophe_are_flagged(self) -> None:
        labels = (
            "wild-type",
            "zero-shot",
            "fine-tuned model",
            "single-cell",
            "two-sided test",
            "self-supervised",
            "model's estimate",
            "train/test split",
            "baseline" + chr(0x2014) + "no augmentation",
            "mean: five seeds",
        )
        for label in labels:
            with self.subTest(label=label):
                self.assertEqual(self.level(label), "WARN")

    def test_a_first_word_with_a_digit_or_a_one_letter_part_is_a_symbol(self) -> None:
        for label in ("log2 fold change", "log10(p)", "x1", "x-axis offset", "z-score", "p-value"):
            with self.subTest(label=label):
                self.assertEqual(self.level(label), "PASS")


class ValidateFigureLogGuardTests(unittest.TestCase):
    def setUp(self) -> None:
        self.module = load_module("validate_figure_log_guard", "validate_figure.py")

    def level(self, *lines: str) -> str:
        return self.module.check_log_guards("\n".join(lines) + "\n", "python").level

    def test_a_log_axis_with_no_check_on_the_data_is_flagged(self) -> None:
        self.assertEqual(self.level('x = table["n_train"].to_numpy()', 'ax.set_xscale("log")'), "WARN")

    def test_a_check_that_is_not_about_the_plotted_values_is_no_guard(self) -> None:
        for line in ("assert len(table) > 0", "assert fig.get_figwidth() > 0", "assert np.all(np.diff(x) > 0)"):
            with self.subTest(line=line):
                self.assertEqual(self.level(line, 'ax.set_xscale("log")'), "WARN")

    def test_a_positivity_check_on_the_data_is_a_guard(self) -> None:
        guards = (
            'assert (summary["n_train"].to_numpy() > 0).all()',
            "assert np.all(x > 0)",
            "assert x.min() > 0",
            "if (x <= 0).any(): raise ValueError('a log axis needs positive values')",
            "if np.any(x <= 0): raise ValueError('a log axis needs positive values')",
            'table = table[table["n_train"] > 0]',
            "x = np.clip(x, 1e-12, None)",
            "stopifnot(all(x > 0))",
        )
        for line in guards:
            with self.subTest(line=line):
                self.assertEqual(self.level(line, 'ax.set_xscale("log")'), "PASS")
                self.assertEqual(self.level(line, "y = np.log10(x)"), "PASS")


    def test_a_clip_or_filter_that_does_not_keep_the_values_positive_is_no_guard(self) -> None:
        lines = (
            "colour = np.clip(base_colour + 0.2, 0, 1)",
            "y = np.clip(y, 0, None)",
            "kept = [name for name in names if len(name) > 0]",
        )
        for line in lines:
            with self.subTest(line=line):
                self.assertEqual(self.level(line, 'ax.set_xscale("log")'), "WARN")

    def test_a_clip_with_a_positive_floor_is_a_guard(self) -> None:
        for line in ("x = np.clip(x, 0.001, 10)", "x = np.clip(x, a_min=1e-9, a_max=None)", "values = values[values > 0]"):
            with self.subTest(line=line):
                self.assertEqual(self.level(line, 'ax.set_xscale("log")'), "PASS")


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
