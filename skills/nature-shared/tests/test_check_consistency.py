from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "check_consistency.py"
SPEC = importlib.util.spec_from_file_location("check_consistency", SCRIPT)
assert SPEC and SPEC.loader
CHECKER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = CHECKER
SPEC.loader.exec_module(CHECKER)


class ConsistencyCheckerTests(unittest.TestCase):
    def run_text(
        self,
        text: str,
        groups: dict[str, tuple[str, ...]] | None = None,
    ) -> list[object]:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manuscript.tex"
            path.write_text(text, encoding="utf-8")
            return CHECKER.run_checks([path], groups)

    def test_clean_text_has_no_findings(self) -> None:
        findings = self.run_text(
            "This study used a 35 mm specimen and obtained values of 8.26 and 9.14.",
            CHECKER.DEFAULT_TERM_GROUPS,
        )
        self.assertEqual([], findings)

    def test_term_variants_are_reported(self) -> None:
        findings = self.run_text(
            "This study defines the task. Later, this work reports the results.",
            CHECKER.DEFAULT_TERM_GROUPS,
        )
        self.assertIn("TERM_VARIANTS_PRESENT", {item.code for item in findings})

    def test_numeric_precision_variants_are_reported(self) -> None:
        findings = self.run_text("The score was 8.26 in Table 1 and 8.260 in the abstract.")
        self.assertIn("NUMERIC_PRECISION_VARIANT", {item.code for item in findings})

    def test_equivalent_length_units_are_reported(self) -> None:
        findings = self.run_text("The cover was 35 mm in Methods and 3.5 cm in the caption.")
        self.assertIn(
            "EQUIVALENT_LENGTH_UNIT_VARIANT",
            {item.code for item in findings},
        )

    def test_custom_term_group_is_supported(self) -> None:
        findings = self.run_text(
            "The test specimen was loaded. Each sample was then measured.",
            {"test-object": ("specimen", "sample")},
        )
        self.assertIn("TERM_VARIANTS_PRESENT", {item.code for item in findings})

    def test_number_at_end_of_sentence_is_matched(self) -> None:
        self.assertEqual(["0.05"], CHECKER.NUMBER_PATTERN.findall("The effect was 0.05."))
        self.assertEqual(["0.05", "12"], CHECKER.NUMBER_PATTERN.findall("p = 0.05, n = 12."))
        self.assertEqual([], CHECKER.NUMBER_PATTERN.findall("See version 1.2.3 for details"))

    def test_precision_variants_are_found_when_a_number_ends_a_sentence(self) -> None:
        sources = {
            Path("a.md"): "The effect was 0.05.",
            Path("b.md"): "The effect was 0.050 (Table 1).",
        }
        self.assertTrue(CHECKER.check_numeric_precision(sources))

    def test_millimolar_is_not_a_length(self) -> None:
        self.assertEqual([], [m.group(0) for m in CHECKER.LENGTH_PATTERN.finditer("Add 10 mM NaCl.")])
        sources = {Path("a.md"): "Add 10 mM NaCl.", Path("b.md"): "Scale bar 1 cm."}
        self.assertEqual([], CHECKER.check_equivalent_length_units(sources))

    def test_real_equivalent_lengths_are_still_reported(self) -> None:
        sources = {Path("a.md"): "The scale bar is 10 mm.", Path("b.md"): "The scale bar is 1 cm."}
        self.assertTrue(CHECKER.check_equivalent_length_units(sources))

    def unit_findings(self, text: str) -> list[object]:
        return [item for item in self.run_text(text) if item.code.startswith("EQUIVALENT_")]

    def test_dotted_standard_deviation_abbreviation_is_a_variant(self) -> None:
        findings = self.run_text(
            "Ratios are mean ± standard deviation over three runs. Fig. S7 reports mean ± s.d. over the same runs.",
            CHECKER.DEFAULT_TERM_GROUPS,
        )
        messages = [item.message for item in findings if item.code == "TERM_VARIANTS_PRESENT"]
        self.assertEqual(1, len(messages))
        self.assertIn("standard deviation=1", messages[0])
        self.assertIn("s.d.=1", messages[0])

    def test_dotted_abbreviation_inside_a_longer_one_is_not_counted(self) -> None:
        findings = self.run_text(
            "The standard deviation was small. The backbone r.m.s.d. was 1.2 after refinement.",
            CHECKER.DEFAULT_TERM_GROUPS,
        )
        self.assertEqual([], [item for item in findings if item.code == "TERM_VARIANTS_PRESENT"])

    def test_equivalent_energies_are_reported(self) -> None:
        findings = self.unit_findings("The barrier is 0.25 eV for co-doping and 250 meV for Ga-only doping.")
        self.assertEqual(["EQUIVALENT_ENERGY_UNIT_VARIANT"], [item.code for item in findings])
        self.assertIn("0.25 eV", findings[0].message)
        self.assertIn("eV=1", findings[0].message)
        self.assertIn("meV=1", findings[0].message)

    def test_milli_and_mega_prefixes_are_distinct(self) -> None:
        self.assertEqual([], self.unit_findings("One peak lies at 5 MeV and another at 5 meV."))
        findings = self.unit_findings("One peak lies at 5 MeV, listed as 5,000 keV in Table 2.")
        self.assertEqual(["EQUIVALENT_ENERGY_UNIT_VARIANT"], [item.code for item in findings])

    def test_per_atom_energies_are_compared_only_with_each_other(self) -> None:
        self.assertEqual([], self.unit_findings("The MAE is 3.1 meV/atom. The barrier is 0.0031 eV."))
        for other in ("0.0031 eV/atom", "0.0031 eV per atom", "0.0031 eV atom−1", "0.0031 eV atom$^{-1}$"):
            with self.subTest(other=other):
                findings = self.unit_findings(f"The MAE is 3.1 meV/atom in the text and {other} in Table 1.")
                self.assertEqual(["EQUIVALENT_ENERGY_UNIT_VARIANT"], [item.code for item in findings])
                self.assertIn("0.0031 eV/atom", findings[0].message)

    def test_per_formula_unit_spellings_agree(self) -> None:
        findings = self.unit_findings("The gain is 5 meV/f.u. in the text and 0.005 eV per f.u. in Table 3.")
        self.assertEqual(["EQUIVALENT_ENERGY_UNIT_VARIANT"], [item.code for item in findings])
        self.assertIn("0.005 eV/f.u", findings[0].message)

    def test_equivalent_times_with_a_thousands_separator_are_reported(self) -> None:
        findings = self.unit_findings("Each run lasted 2 ns. Trajectories of 2,000 ps were analysed.")
        self.assertEqual(["EQUIVALENT_TIME_UNIT_VARIANT"], [item.code for item in findings])
        self.assertIn("ns=1", findings[0].message)
        self.assertIn("ps=1", findings[0].message)

    def test_thousands_separator_is_part_of_the_number(self) -> None:
        self.assertEqual([], self.unit_findings("The beam was 1,250 mm long and the gauge 25 cm."))
        self.assertEqual(
            ["EQUIVALENT_LENGTH_UNIT_VARIANT"],
            [item.code for item in self.unit_findings("The beam was 1,250 mm long, or 1.25 m.")],
        )

    def test_pressures_and_micro_prefixed_units_are_reported(self) -> None:
        cases = {
            "EQUIVALENT_PRESSURE_UNIT_VARIANT": "The modulus is 150 GPa in the text and 150,000 MPa in Table 2.",
            "EQUIVALENT_VOLUME_UNIT_VARIANT": "Add 0.5 mL of buffer; the legend says 500 µl.",
            "EQUIVALENT_CONCENTRATION_UNIT_VARIANT": "Cells received 2 mM drug (2,000 μM in the legend).",
            "EQUIVALENT_VOLTAGE_UNIT_VARIANT": "The window is 1.5 V in the text and 1,500 mV in the caption.",
        }
        for code, text in cases.items():
            with self.subTest(code=code):
                self.assertEqual([code], [item.code for item in self.unit_findings(text)])

    def test_powers_of_a_unit_are_not_that_unit(self) -> None:
        for area in ("50 cm2", "50 cm^2", "50 cm²", "50 cm$^{2}$", "50 cm−1", "50 cm-1", "50\\,\\mathrm{cm}^{-1}"):
            with self.subTest(area=area):
                self.assertEqual([], self.unit_findings(f"The value is {area}. The plate is 0.5 m wide."))

    def test_panel_labels_are_not_quantities(self) -> None:
        self.assertEqual([], self.unit_findings("Fig. 1h shows the response after 60 min."))
        self.assertEqual([], self.unit_findings("Fig. 2m shows a 200 cm beam."))

    def test_zero_is_not_a_unit_variant(self) -> None:
        self.assertEqual([], self.unit_findings("The offset was 0 mm at rest and 0 cm after loading."))

    def test_two_spellings_of_one_unit_count_as_one_unit(self) -> None:
        self.assertEqual([], self.unit_findings("Grains of 5 µm, 5 μm and 5 um were counted."))
        findings = self.unit_findings("Add 5 mL of buffer, then 5 ml of water (0.005 L each).")
        self.assertEqual(["EQUIVALENT_VOLUME_UNIT_VARIANT"], [item.code for item in findings])
        self.assertIn("L=1", findings[0].message)
        self.assertIn("mL=2", findings[0].message)

    def test_compound_denominators_are_not_read_as_plain_quantities(self) -> None:
        cases = (
            "The conductivity is 0.5 W/m·K and the laser delivers 500 mW.",
            "The heat capacity is 0.5 J/(g·K); each pulse carries 500 mJ.",
            "Entropy rose by 5 mJ/mol·K; the pulse energy was 0.005 J/mo.",
        )
        for text in cases:
            with self.subTest(text=text):
                self.assertEqual([], self.unit_findings(text))

    def test_abbreviations_after_a_number_are_not_units(self) -> None:
        self.assertEqual([], self.unit_findings("Values within 3 s.d. of the mean were kept; frames last 3,000 ms."))
        self.assertEqual([], self.unit_findings("Doping reached 5 mol.% Ga; the batch held 5,000 mmol."))

    def test_hyphenated_words_after_a_number_are_not_units(self) -> None:
        self.assertEqual([], self.unit_findings("The 3 V-shaped grooves were cut; the bias was 3,000 mV."))
        self.assertEqual(
            ["EQUIVALENT_LENGTH_UNIT_VARIANT"],
            [item.code for item in self.unit_findings("A 5 mm-thick plate, 0.5 cm in the caption.")],
        )

    def test_decomposed_angstrom_is_a_length_not_a_current(self) -> None:
        findings = self.unit_findings("The bond is 1.54 Å long (154 pm); the current was 1,540 mA.")
        self.assertEqual(["EQUIVALENT_LENGTH_UNIT_VARIANT"], [item.code for item in findings])

    def test_numbers_in_inline_math_are_read(self) -> None:
        findings = self.unit_findings("The barrier is $0.25$~eV in the text and $250$ meV in Table 1.")
        self.assertEqual(["EQUIVALENT_ENERGY_UNIT_VARIANT"], [item.code for item in findings])

    def test_footnote_markers_are_not_powers(self) -> None:
        findings = self.unit_findings("The barrier is 0.25 eV$^{a}$ in Table 1 and 250 meV in the text.")
        self.assertEqual(["EQUIVALENT_ENERGY_UNIT_VARIANT"], [item.code for item in findings])

    def test_author_initials_are_not_a_standard_deviation_variant(self) -> None:
        findings = self.run_text(
            "S.D. and J.K. designed the study. Error bars show the standard deviation.",
            CHECKER.DEFAULT_TERM_GROUPS,
        )
        self.assertEqual([], [item for item in findings if item.code == "TERM_VARIANTS_PRESENT"])

    def test_a_percent_sign_in_markdown_does_not_hide_the_rest_of_the_line(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manuscript.md"
            path.write_text(
                "Accuracy rose by 12% and the barrier is 0.25 eV.\n\nElsewhere it is 250 meV.\n",
                encoding="utf-8",
            )
            findings = CHECKER.run_checks([path])
        self.assertEqual(["EQUIVALENT_ENERGY_UNIT_VARIANT"], [item.code for item in findings])

    def test_latex_comments_are_still_ignored(self) -> None:
        self.assertEqual([], self.unit_findings("The barrier is 0.25 eV. % earlier draft: 250 meV\n"))
        self.assertEqual(
            ["EQUIVALENT_ENERGY_UNIT_VARIANT"],
            [item.code for item in self.unit_findings("A gain of 12\\% moves 0.25 eV to 250 meV.\n")],
        )

    def test_equivalent_length_helper_ignores_other_quantities(self) -> None:
        sources = {Path("a.md"): "The barrier is 0.25 eV.", Path("b.md"): "The barrier is 250 meV."}
        self.assertEqual([], CHECKER.check_equivalent_length_units(sources))
        self.assertEqual(
            ["EQUIVALENT_ENERGY_UNIT_VARIANT"],
            [item.code for item in CHECKER.check_equivalent_units(sources)],
        )


class ConsoleEncodingTests(unittest.TestCase):
    """A redirected stream takes the console code page on Windows; the checker must still write."""

    def run_checker(self, text: str, *options: str) -> subprocess.CompletedProcess:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manuscript.md"
            path.write_text(text, encoding="utf-8")
            # cp1252 has no Greek letters: the ANSI code page of a redirected stream on a western Windows.
            environment = {**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"}
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(path), *options], capture_output=True, env=environment
            )

    def test_a_greek_mu_in_a_finding_is_written_as_utf8(self) -> None:
        text = "The grain size was 5 " + chr(0x3BC) + "m. Later it was 5000 nm."
        for options in ((), ("--json",)):
            with self.subTest(options=options):
                result = self.run_checker(text, *options)
                self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
                self.assertIn("5 " + chr(0x3BC) + "m", result.stdout.decode("utf-8"))

    def test_a_file_that_cannot_be_read_gives_its_own_exit_code(self) -> None:
        # Exit code 1 means findings under --fail-on-findings; a missing file or a folder is 2.
        with tempfile.TemporaryDirectory() as directory:
            for target in (Path(directory) / "absent.md", Path(directory)):
                with self.subTest(target=target.name):
                    result = subprocess.run(
                        [sys.executable, str(SCRIPT), str(target), "--fail-on-findings"], capture_output=True
                    )
                    self.assertEqual(result.returncode, 2)
                    self.assertNotIn(b"Traceback", result.stderr)
                    self.assertIn(target.name.encode(), result.stderr)

    def test_a_crash_cannot_be_mistaken_for_findings(self) -> None:
        text = "The grain size was 5 " + chr(0x3BC) + "m. Later it was 5000 nm."
        result = self.run_checker(text, "--fail-on-findings")
        self.assertEqual(result.returncode, 1)
        self.assertNotIn(b"Traceback", result.stderr)
        self.assertIn("EQUIVALENT_LENGTH_UNIT_VARIANT", result.stdout.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
