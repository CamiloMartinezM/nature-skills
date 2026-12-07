#!/usr/bin/env python3
"""Find mechanically detectable consistency risks in manuscript text files."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Iterable, Sequence


DEFAULT_TERM_GROUPS = {
    "self-reference": ("this study", "this work", "this paper", "this article"),
    "standard-deviation": ("standard deviation", "SD", "s.d.", "Std"),
}


@dataclass(frozen=True)
class UnitFamily:
    """Units of one quantity that differ only by a constant factor."""

    quantity: str
    base: str
    factors: dict[str, Decimal]


def _family(quantity: str, base: str, factors: dict[str, str]) -> UnitFamily:
    return UnitFamily(quantity, base, {unit: Decimal(factor) for unit, factor in factors.items()})


# Symbols are case-sensitive: "mM" is millimolar and "MeV" is not "meV". The micro prefix is
# spelled "u" here; the patterns also accept the micro sign and the Greek letter mu. When two
# spellings share a factor ("mL" and "ml"), the first one listed names the unit in reports.
UNIT_FAMILIES = (
    _family(
        "length",
        "m",
        {"pm": "1e-12", "\u00c5": "1e-10", "nm": "1e-9", "um": "1e-6", "mm": "1e-3", "cm": "1e-2", "m": "1", "km": "1e3"},
    ),
    _family("mass", "g", {"ng": "1e-9", "ug": "1e-6", "mg": "1e-3", "g": "1", "kg": "1e3"}),
    _family(
        "time",
        "s",
        {"fs": "1e-15", "ps": "1e-12", "ns": "1e-9", "us": "1e-6", "ms": "1e-3", "s": "1", "min": "60", "h": "3600"},
    ),
    _family(
        "volume",
        "L",
        {"nL": "1e-9", "uL": "1e-6", "mL": "1e-3", "L": "1", "nl": "1e-9", "ul": "1e-6", "ml": "1e-3", "l": "1"},
    ),
    _family("amount", "mol", {"pmol": "1e-12", "nmol": "1e-9", "umol": "1e-6", "mmol": "1e-3", "mol": "1"}),
    _family("concentration", "M", {"pM": "1e-12", "nM": "1e-9", "uM": "1e-6", "mM": "1e-3", "M": "1"}),
    _family("energy", "eV", {"meV": "1e-3", "eV": "1", "keV": "1e3", "MeV": "1e6", "GeV": "1e9"}),
    _family("energy", "J", {"mJ": "1e-3", "J": "1", "kJ": "1e3", "MJ": "1e6"}),
    _family("energy", "cal", {"cal": "1", "kcal": "1e3"}),
    _family("pressure", "Pa", {"Pa": "1", "hPa": "1e2", "kPa": "1e3", "MPa": "1e6", "GPa": "1e9"}),
    _family("frequency", "Hz", {"Hz": "1", "kHz": "1e3", "MHz": "1e6", "GHz": "1e9", "THz": "1e12"}),
    _family("voltage", "V", {"uV": "1e-6", "mV": "1e-3", "V": "1", "kV": "1e3"}),
    _family("current", "A", {"nA": "1e-9", "uA": "1e-6", "mA": "1e-3", "A": "1"}),
    _family("power", "W", {"uW": "1e-6", "mW": "1e-3", "W": "1", "kW": "1e3", "MW": "1e6"}),
    _family("force", "N", {"pN": "1e-12", "nN": "1e-9", "uN": "1e-6", "mN": "1e-3", "N": "1", "kN": "1e3"}),
)
LENGTH_FAMILY = UNIT_FAMILIES[0]


@dataclass(frozen=True)
class Finding:
    code: str
    message: str
    evidence: tuple[str, ...]


@dataclass(frozen=True)
class Occurrence:
    path: Path
    line: int
    value: str

    def label(self) -> str:
        return f"{self.path}:{self.line}: {self.value}"


def read_sources(paths: Sequence[Path]) -> dict[Path, str]:
    return {
        path: path.read_text(encoding="utf-8", errors="replace")
        for path in paths
    }


LATEX_SUFFIXES = {".tex", ".ltx", ".latex", ".sty", ".cls", ".bib"}


def is_latex(path: Path) -> bool:
    """A percent sign starts a comment in LaTeX sources and is ordinary text elsewhere."""
    return path.suffix.lower() in LATEX_SUFFIXES


def visible_lines(text: str, latex: bool = True) -> Iterable[tuple[int, str]]:
    """Yield lines after removing Markdown fences and, for LaTeX, unescaped comments."""
    in_fence = False
    for line_number, raw_line in enumerate(text.splitlines(), 1):
        if re.match(r"^\s*```", raw_line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = re.sub(r"(?<!\\)%.*$", "", raw_line) if latex else raw_line
        yield line_number, line


def phrase_pattern(phrase: str) -> re.Pattern[str]:
    escaped = re.escape(phrase).replace(r"\ ", r"\s+")
    # A dotted abbreviation such as "s.d." must not be read out of a longer one such as "r.m.s.d.".
    before = r"\w.-" if "." in phrase else r"\w-"
    prefix = f"(?<![{before}])" if phrase[0].isalnum() else ""
    suffix = r"(?![\w-])" if phrase[-1].isalnum() else ""
    # Initial-letter abbreviations keep their case: "S.D." is usually a pair of author initials.
    flags = 0 if re.fullmatch(r"(?:[A-Za-z]\.)+", phrase) else re.IGNORECASE
    return re.compile(prefix + escaped + suffix, flags)


def find_phrase_occurrences(
    sources: dict[Path, str], phrase: str
) -> list[Occurrence]:
    pattern = phrase_pattern(phrase)
    occurrences: list[Occurrence] = []
    for path, text in sources.items():
        for line_number, line in visible_lines(text, is_latex(path)):
            for match in pattern.finditer(line):
                occurrences.append(Occurrence(path, line_number, match.group(0)))
    return occurrences


def check_term_groups(
    sources: dict[Path, str], groups: dict[str, tuple[str, ...]]
) -> list[Finding]:
    findings: list[Finding] = []
    for group_name, variants in groups.items():
        present: list[tuple[str, list[Occurrence]]] = []
        for variant in variants:
            occurrences = find_phrase_occurrences(sources, variant)
            if occurrences:
                present.append((variant, occurrences))
        if len(present) < 2:
            continue
        counts = ", ".join(f"{variant}={len(items)}" for variant, items in present)
        evidence = tuple(
            occurrence.label()
            for _, items in present
            for occurrence in items[:3]
        )
        findings.append(
            Finding(
                code="TERM_VARIANTS_PRESENT",
                message=f"term group '{group_name}' uses multiple variants: {counts}",
                evidence=evidence,
            )
        )
    return findings


NUMBER_PATTERN = re.compile(r"(?<![\w.])([+-]?(?:\d+\.\d+|\d+))(?!\w|\.\d)")


def decimal_places(token: str) -> int:
    unsigned = token.lstrip("+-")
    return len(unsigned.partition(".")[2]) if "." in unsigned else 0


def check_numeric_precision(sources: dict[Path, str]) -> list[Finding]:
    values: dict[Decimal, dict[int, list[Occurrence]]] = {}
    for path, text in sources.items():
        for line_number, line in visible_lines(text, is_latex(path)):
            for match in NUMBER_PATTERN.finditer(line):
                token = match.group(1)
                try:
                    value = Decimal(token)
                except InvalidOperation:
                    continue
                places = decimal_places(token)
                values.setdefault(value, {}).setdefault(places, []).append(
                    Occurrence(path, line_number, token)
                )

    findings: list[Finding] = []
    for value, precision_groups in values.items():
        if len(precision_groups) < 2:
            continue
        precision_summary = ", ".join(
            f"{places} decimal place(s)={len(items)}"
            for places, items in sorted(precision_groups.items())
        )
        evidence = tuple(
            occurrence.label()
            for _, items in sorted(precision_groups.items())
            for occurrence in items[:3]
        )
        findings.append(
            Finding(
                code="NUMERIC_PRECISION_VARIANT",
                message=f"numeric value {value} appears at multiple precisions: {precision_summary}",
                evidence=evidence,
            )
        )
    return findings


_MICRO = "u\u00b5\u03bc"  # ASCII u, the micro sign, and the Greek letter mu
_MINUS = "\\-\u2212"  # hyphen-minus and the Unicode minus sign
_LETTER = "A-Za-z\u00b5\u03bc\u00c5\u212b"  # letters a unit symbol may contain, with both angstrom signs
_SUPERSCRIPT_DIGITS = {"\u00b9": "1", "\u00b2": "2", "\u00b3": "3"}

# A thousands separator belongs to the number ("1,250 mm"); a number that follows a comma, a
# decimal point, an exponent marker or a caret is a fragment of a longer token and is skipped.
_NUMBER = rf"(?<![\w.,^])(?<![eE^][+{_MINUS}])(?P<number>[+{_MINUS}]?(?:\d{{1,3}}(?:,\d{{3}})+|\d+)(?:\.\d+)?)"
_GAP = r"(?P<gap>(?:\s|~|\\[,;:! ]|\$)*)"
_WRAP = r"\\(?:mathrm|text|textrm)\s*\{\s*"
_WRAP_OPEN = f"(?:{_WRAP})?"
_WRAP_CLOSE = r"(?:\s*\})?"
# The symbol must end the token: "3 s.d." and "5 mol.%" are abbreviations. It must not carry a
# power either: "cm2", "cm^2" and "cm-1" are an area and a wavenumber, not a length. A raised
# letter is a footnote marker, not a power.
_UNIT_END = (
    rf"(?![{_LETTER}0-9%])"
    rf"(?!\.[A-Za-z%])"
    rf"(?!{_WRAP_CLOSE}(?:\$?\s*\^\s*\{{?\s*[{_MINUS}0-9]|[{_MINUS}]\d|<sup>\s*[{_MINUS}0-9]|[\u00b9\u00b2\u00b3\u207b\u207a]))"
)
# What the quantity is "per": "/atom", "per atom", "atom-1" or "atom^{-1}", in any number.
_TAIL_PIECE = (
    rf"\s?/\s?{_WRAP_OPEN}(?P<over>[{_LETTER}]+(?:\.[A-Za-z]+)*\.?)(?![{_LETTER}.]){_WRAP_CLOSE}"
    rf"(?:\^?\{{?(?P<over_power>[23])\}}?|(?P<over_super>[\u00b2\u00b3]))?"
    rf"|\s+per\s+(?P<per>[{_LETTER}]+(?:\.[A-Za-z]+)*\.?)(?![{_LETTER}.])"
    rf"|(?:\s|~|\\,|\u00b7|\u22c5|\\cdot)+{_WRAP_OPEN}(?P<inverse>[{_LETTER}]+){_WRAP_CLOSE}"
    rf"(?:\$?\^\{{?[{_MINUS}](?P<inverse_power>\d)\}}?\$?"
    rf"|[{_MINUS}](?P<inverse_plain>\d)(?!\d)"
    rf"|\u207b(?P<inverse_super>[\u00b9\u00b2\u00b3]))"
)
_TAIL_PIECE_PATTERN = re.compile(_TAIL_PIECE)
_TAIL = "(?P<tail>(?:" + re.sub(r"\(\?P<\w+>", "(?:", _TAIL_PIECE) + ")*)"
# A product or a further quotient (millipascal seconds, watts per metre kelvin) makes a
# different quantity; it is left alone when its denominator cannot be read as a whole.
_NO_PRODUCT = r"(?!\s*(?:\u00b7|\u22c5|\\cdot)|\s?/)"
_HYPHENATED_WORD = re.compile(r"-[A-Za-z]")


def normalized_unit(unit: str) -> str:
    """Fold the spellings of the micro prefix and of the angstrom sign into one."""
    return unit.replace("\u00b5", "u").replace("\u03bc", "u").replace("\u212b", "\u00c5")


def unit_pattern(family: UnitFamily) -> re.Pattern[str]:
    """Match a number followed by one of the family's symbols; case-sensitive on purpose."""
    spellings = []
    for symbol in sorted(family.factors, key=len, reverse=True):
        if symbol.startswith("u"):
            spellings.append(f"[{_MICRO}]{re.escape(symbol[1:])}")
        elif symbol == "\u00c5":
            spellings.append("[\u00c5\u212b]")
        else:
            spellings.append(re.escape(symbol))
    unit = f"(?P<wrap>{_WRAP})?(?P<unit>{'|'.join(spellings)})"
    return re.compile(_NUMBER + _GAP + unit + _UNIT_END + _WRAP_CLOSE + _TAIL + _NO_PRODUCT)


LENGTH_PATTERN = unit_pattern(LENGTH_FAMILY)


def tail_key(tail: str) -> str:
    """Reduce "/atom", "per atom" and "atom-1" to one spelling, so like is compared with like."""
    parts = []
    for piece in _TAIL_PIECE_PATTERN.finditer(tail):
        symbol = piece.group("over") or piece.group("per") or piece.group("inverse")
        power = (
            piece.group("over_power")
            or _SUPERSCRIPT_DIGITS.get(piece.group("over_super"))
            or piece.group("inverse_power")
            or piece.group("inverse_plain")
            or _SUPERSCRIPT_DIGITS.get(piece.group("inverse_super"))
            or "1"
        )
        symbol = normalized_unit(symbol.rstrip("."))
        parts.append(f"/{symbol}" if power == "1" else f"/{symbol}^{power}")
    return "".join(sorted(parts))


def plain_decimal(value: Decimal) -> str:
    return format(value.normalize(), "f")


def check_equivalent_units(
    sources: dict[Path, str], families: Sequence[UnitFamily] = UNIT_FAMILIES
) -> list[Finding]:
    """Report one quantity value written in two units, such as 0.25 eV and 250 meV.

    Only units of one family are compared, and only when they are "per" the same thing, so
    3.1 meV/atom is not set against a plain 0.0031 eV.
    """
    findings: list[Finding] = []
    for family in families:
        pattern = unit_pattern(family)
        names: dict[Decimal, str] = {}
        for symbol, factor in family.factors.items():
            names.setdefault(factor, symbol)
        values: dict[tuple[str, Decimal], dict[str, list[Occurrence]]] = {}
        for path, text in sources.items():
            for line_number, line in visible_lines(text, is_latex(path)):
                line = unicodedata.normalize("NFC", line)  # "A" plus a combining ring is the angstrom sign
                for match in pattern.finditer(line):
                    symbol = normalized_unit(match.group("unit"))
                    if len(symbol) == 1:
                        if not (match.group("gap") or match.group("wrap")):
                            continue  # "Fig. 1h" is a panel label, not one hour
                        if _HYPHENATED_WORD.match(line, match.end("unit")):
                            continue  # "3 V-shaped" and "2 A-site" are words, not volts or amperes
                    amount = Decimal(match.group("number").replace(",", "").replace("\u2212", "-"))
                    if not amount:
                        continue  # zero is the same in every unit
                    factor = family.factors[symbol]
                    tail = tail_key(match.group("tail"))
                    values.setdefault((tail, amount * factor), {}).setdefault(
                        names[factor] + tail, []
                    ).append(Occurrence(path, line_number, match.group(0)))

        for (tail, amount), unit_groups in values.items():
            if len(unit_groups) < 2:
                continue
            counts = ", ".join(
                f"{unit}={len(items)}" for unit, items in sorted(unit_groups.items())
            )
            evidence = tuple(
                occurrence.label()
                for _, items in sorted(unit_groups.items())
                for occurrence in items[:3]
            )
            findings.append(
                Finding(
                    code=f"EQUIVALENT_{family.quantity.upper()}_UNIT_VARIANT",
                    message=(
                        f"equivalent {family.quantity} {plain_decimal(amount)} {family.base}{tail}"
                        f" appears in multiple units: {counts}"
                    ),
                    evidence=evidence,
                )
            )
    return findings


def check_equivalent_length_units(sources: dict[Path, str]) -> list[Finding]:
    """Length-only form of :func:`check_equivalent_units`, kept for callers of the earlier name."""
    return check_equivalent_units(sources, (LENGTH_FAMILY,))


def parse_term_group(value: str) -> tuple[str, tuple[str, ...]]:
    name, separator, raw_variants = value.partition("=")
    variants = tuple(item.strip() for item in raw_variants.split("|") if item.strip())
    if not separator or not name.strip() or len(variants) < 2:
        raise argparse.ArgumentTypeError(
            "term groups must use NAME=variant one|variant two with at least two variants"
        )
    return name.strip(), variants


def run_checks(
    paths: Sequence[Path],
    term_groups: dict[str, tuple[str, ...]] | None = None,
) -> list[Finding]:
    sources = read_sources(paths)
    findings = check_term_groups(sources, term_groups or {})
    findings.extend(check_numeric_precision(sources))
    findings.extend(check_equivalent_units(sources))
    return findings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find terminology, numeric-precision, and equivalent-unit variants."
    )
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument(
        "--term-group",
        action="append",
        default=[],
        type=parse_term_group,
        metavar="NAME=TERM|VARIANT",
        help="Add a manuscript-specific terminology group. Repeat as needed.",
    )
    parser.add_argument(
        "--no-default-term-groups",
        action="store_true",
        help="Disable the built-in self-reference and standard-deviation groups.",
    )
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument(
        "--fail-on-findings",
        action="store_true",
        help="Return exit status 1 when warnings are found.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    # A redirected stream takes the ANSI code page on Windows, which cannot write a Greek
    # letter such as the mu of a unit. The output is UTF-8 wherever it goes; each stream keeps
    # its own way of handling a character it cannot write.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors=stream.errors)
    args = build_parser().parse_args(argv)
    groups = {} if args.no_default_term_groups else dict(DEFAULT_TERM_GROUPS)
    groups.update(dict(args.term_group))
    try:
        findings = run_checks(args.paths, groups)
    except OSError as error:
        # Exit code 1 is taken by --fail-on-findings; a file that cannot be read is another matter.
        print(f"check_consistency.py: cannot read {error.filename or error}: {error.strerror or error}", file=sys.stderr)
        return 2

    if args.as_json:
        print(json.dumps([asdict(item) for item in findings], ensure_ascii=False, indent=2))
    elif findings:
        for finding in findings:
            print(f"{finding.code}\t{finding.message}")
            for item in finding.evidence:
                print(f"  {item}")
    else:
        print("No mechanical consistency warnings found.")

    return 1 if findings and args.fail_on_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
