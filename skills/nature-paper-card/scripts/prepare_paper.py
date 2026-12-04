#!/usr/bin/env python3
"""Prepare a stable source bundle for the nature-paper-card workflow."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, NamedTuple


SECTION_NAMES = {
    "abstract",
    "introduction",
    "background",
    "related work",
    "method",
    "methods",
    "methodology",
    "experiments",
    "experimental setup",
    "experimental results",
    "results",
    "method analysis",
    "discussion",
    "limitations",
    "conclusion",
    "conclusions",
    "acknowledgments",
    "acknowledgements",
    "references",
    "appendix",
}

# A caption opens its line with a label: "Figure 2: ...", "Fig. 2 | ...",
# "Table 2. ...", "Extended Data Fig. 2 | ...", "Supplementary Table S2 - ...".
# The number can be a chapter's ("Table 2.1"), an appendix's ("Figure A1") or
# an upper-case Roman numeral ("TABLE II"), and can follow its label without a
# space ("Fig.1"). `strong` is a colon or pipe, which running text seldom puts
# after a label. `weak` is a period or dash, which the end of a wrapped
# sentence gives too. A label that only ends at a space is a caption when its
# source or its layout says it is.
CAPTION_RE = re.compile(
    r"^\s*(?:(?P<series>Extended\s+Data|Supplement(?:ary|al))\s+)?"
    r"(?P<kind>Fig(?:ure|\.)?|Table|Scheme|Chart|Box|Algorithm)"
    r"(?:\s*(?P<number>(?:S|(?-i:[A-Z])\.?)?\d+(?:\.\d+){0,2})(?P<panel>[A-Za-z])?"
    r"|\s+(?P<roman>(?-i:(?=[IVX])X{0,3}(?:I[XV]|V?I{0,3}))))"
    r"(?:\s*(?P<strong>[:|])|(?P<weak>\.(?=\s|$)|\s*\u2014|\s+[\u2013-](?=\s))|(?=\s|$))"
    r"\s*(?P<text>.*)$",
    re.I,
)
SERIES_AT_LINE_END_RE = re.compile(r"\b(?:Extended\s+Data|Supplement(?:ary|al))\s*$", re.I)
SENTENCE_END_RE = re.compile(r"[.!?:][)\]'\"\u2019\u201d]*$")
# Nature prints this under a figure whose caption did not fit on its page.
PLACEHOLDER_RE = re.compile(r"see\s+(?:the\s+)?next\s+page\s+for\s+(?:the\s+)?caption\b", re.I)
# How far to trust that a line opens a caption. A higher rank replaces a lower one.
PLACEHOLDER, TENTATIVE, CERTAIN = range(3)
CAPTION_LISTS = {"Figure": "figures", "Table": "tables"}
ROMAN_DIGITS = {"I": 1, "V": 5, "X": 10}
EQUATION_RE = re.compile(r"\((\d{1,2})\)\s*$")
PRINTED_PAGE_RE = re.compile(r"^\s*(\d{4,6})\s*$", re.M)
PAGE_LOCATOR_FIELDS = ("page", "page_number", "pdf_page")
POSITIVE_INTEGER_RE = re.compile(r"^[1-9]\d*$")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return "\n".join(line.rstrip() for line in text.splitlines()).strip()


def printed_page_label(text: str) -> str | None:
    candidates = PRINTED_PAGE_RE.findall(text)
    return candidates[-1] if candidates else None


def heading_candidates(
    text: str, pdf_page: int | None, printed_page: str | None
) -> list[dict[str, Any]]:
    headings: list[dict[str, Any]] = []
    for line in text.splitlines():
        value = " ".join(line.split()).strip(" :")
        lower = value.lower()
        numbered = re.match(r"^(?:\d+(?:\.\d+)*)\s+([A-Z][A-Za-z0-9 ,/&-]{2,80})$", value)
        if lower in SECTION_NAMES or numbered:
            headings.append(
                {
                    "title": value,
                    "pdf_page": pdf_page,
                    "printed_page": printed_page,
                }
            )
    return headings


class LineLayout(NamedTuple):
    """How a PDF page sets a line that opens with a label."""

    opens_block: bool  # the line is the first of its text block
    wrapped: bool  # the line above it stops mid-sentence at the right margin
    restyled: bool  # the label is in another font than the body text
    resized: bool  # the label is in another size than the body text
    bold: bool


def caption_start(
    line: str,
    previous: str = "",
    caption_block: bool = False,
    layout: LineLayout | None = None,
) -> tuple[str, str, int, str] | None:
    """Return the inventory list, ID, rank and text of the caption `line` opens.

    `previous` is the line above. `caption_block` marks the first line of a
    block that its source already identifies as a caption. `layout` is how a
    PDF sets the line; other sources have none.
    """
    match = CAPTION_RE.match(line)
    # A sentence that wraps in front of a label leaves it at the start of a line.
    if not match or (layout and layout.wrapped):
        return None
    series, kind, panel = match.group("series", "kind", "panel")
    number = match["number"] or match["roman"]
    text = match["text"].strip()
    rank = CERTAIN
    if not (match["strong"] or caption_block):
        # "Fig. 2." under a line that ends in "Extended Data" is not a main figure.
        if SERIES_AT_LINE_END_RE.search(previous):
            return None
        # A PDF opens a text block with a caption and sets its label apart from the body text.
        typeset_as_caption = bool(
            layout and layout.opens_block and (layout.restyled or layout.resized)
        )
        if match["weak"]:
            # "Fig. 2a." also ends a sentence about one panel.
            if panel and not typeset_as_caption:
                return None
            rank = CERTAIN if typeset_as_caption else TENTATIVE
        # Without a separator, "Fig. 2 Title" is a caption only when typeset as
        # one. A paragraph can open with a bold "Fig. 2 shows" in body size, and
        # a table cell can hold "Fig. 2" alone, where a caption label that
        # stands alone on its line is bold or upper case, as in "TABLE I".
        elif (
            not typeset_as_caption
            or panel
            or (text[:1].islower() and not layout.resized)
            or not (text or layout.bold or kind.isupper())
        ):
            return None
    if PLACEHOLDER_RE.match(text):
        rank = PLACEHOLDER
    kind = "Figure" if kind[0] in "Ff" else kind.capitalize()
    if series:
        series = "Extended Data" if series[0] in "Ee" else "Supplementary"
    if series == "Extended Data":
        list_name = "extended_data"
    elif series or number[0] in "Ss":
        list_name = "supplementary"
    else:
        list_name = CAPTION_LISTS.get(kind, "other_display_items")
    item_id = " ".join(filter(None, (series, kind, number + (panel or ""))))
    return list_name, item_id, rank, text


def collect_caption(
    lines: list[str], start: int, opening: str, layout: dict[str, LineLayout]
) -> str:
    """Join the caption text that opens on line `start` with the lines it runs on to."""
    parts = [opening]
    for line in lines[start + 1 : start + 4]:
        value = " ".join(line.split())
        next_caption = caption_start(value, layout=layout.get(line.strip()))
        if not value or next_caption or value.lower() in SECTION_NAMES:
            break
        # A short capitalised line is a heading, unless it is the title under a lone label.
        if any(parts) and re.match(r"^[A-Z][A-Za-z ]{2,40}$", value) and not value.endswith("."):
            break
        parts.append(value)
    return " ".join(part for part in parts if part)


def natural_key(item_id: str) -> tuple[str, str, list[int], str]:
    """Order IDs by label, then appendix letter, number and panel: 2, 2a, 10, A1; II, IX."""
    label, number = item_id.rsplit(" ", 1)
    match = re.match(r"(\D*?)\.?(\d+(?:\.\d+)*)(.*)", number)
    if match:
        return label, match[1], [int(part) for part in match[2].split(".")], match[3]
    digits = [ROMAN_DIGITS.get(letter, 0) for letter in number]
    value = sum(-digit if digit < after else digit for digit, after in zip(digits, digits[1:] + [0]))
    return label, "", [value], ""


def evidence_from_pages(pages: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    captions: dict[str, tuple[str, dict[str, Any]]] = {}
    ranks: dict[str, int] = {}
    equations: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()

    for page in pages:
        lines = page["text"].splitlines()
        # A source-map unit is one block and carries the type its source gave
        # it, if any. A PDF page carries the layout of its label lines instead.
        block_type = page.get("block_type")
        layout = page.get("layout", {})
        for index, line in enumerate(lines):
            # A table row can open with a figure label and a cell delimiter. An
            # untyped block shows its rows by their three or more cells.
            table_row = (
                block_type == "table_row"
                or (block_type == "table" and index > 0)
                or ("block_type" in page and block_type != "caption" and line.count(" | ") > 1)
            )
            caption = None
            if not table_row:
                caption = caption_start(
                    line,
                    previous=lines[index - 1] if index else "",
                    caption_block=block_type == "caption" and index == 0,
                    layout=layout.get(line.strip()),
                )
            if caption:
                list_name, item_id, rank, opening = caption
                # The first caption of an ID wins, unless a later one ranks higher.
                if rank > ranks.get(item_id, -1):
                    item = {
                        "id": item_id,
                        "caption": collect_caption(lines, index, opening, layout),
                        "pdf_page": page["pdf_page"],
                        "printed_page": page.get("printed_page"),
                    }
                    captions[item_id] = (list_name, item)
                    ranks[item_id] = rank

            equation_match = EQUATION_RE.search(line)
            if equation_match:
                number = equation_match.group(1)
                key = ("Equation", number)
                if key not in seen:
                    seen.add(key)
                    context_start = max(0, index - 3)
                    equations.append(
                        {
                            "id": f"Equation {number}",
                            "context": " ".join(lines[context_start : index + 1]).strip(),
                            "pdf_page": page["pdf_page"],
                            "printed_page": page.get("printed_page"),
                        }
                    )

    # `figures` and `tables` hold the main items. Extended Data and Supplementary
    # items have their own lists, where every kind of item shares one list.
    # Schemes, charts, boxes and algorithms of the main text share another.
    inventory: dict[str, list[dict[str, Any]]] = {
        "figures": [],
        "tables": [],
        "equations": equations,
        "extended_data": [],
        "supplementary": [],
        "other_display_items": [],
    }
    for list_name, item in captions.values():
        inventory[list_name].append(item)
    return {
        key: sorted(items, key=lambda item: natural_key(item["id"]))
        for key, items in inventory.items()
    }


def label_layouts(document: Any, flags: int) -> list[dict[str, LineLayout]]:
    """Return, page by page, the layout of each line that opens with a label.

    Lines are keyed by their text. The body text is the font and size that set
    most of the document.
    """
    styles: Counter[tuple[str, float]] = Counter()
    pages: list[dict[str, tuple[bool, bool, str, float, bool]]] = []
    for page in document:
        found: dict[str, tuple[bool, bool, str, float, bool]] = {}
        for block in page.get_text("dict", flags=flags)["blocks"]:
            lines = block.get("lines", [])
            margin = max((line["bbox"][2] for line in lines), default=0.0)
            for index, line in enumerate(lines):
                spans = [span for span in line["spans"] if span["text"].strip()]
                for span in spans:
                    styles[span["font"], round(span["size"], 1)] += len(span["text"])
                text = "".join(span["text"] for span in line["spans"]).strip()
                match = CAPTION_RE.match(text)
                if not match or text in found:
                    continue
                label = spans[0]
                wrapped = False
                if index:
                    # A sentence wraps where its next word, here the label, no
                    # longer fits: the line above is body text of the same
                    # size and left edge that stops short of a sentence end
                    # with less room at the right margin than the label takes.
                    above = lines[index - 1]
                    left, _, right, _ = line["bbox"]
                    label_width = (right - left) * match.start("text") / len(text)
                    above_text = "".join(span["text"] for span in above["spans"]).rstrip()
                    wrapped = (
                        abs(above["spans"][-1]["size"] - label["size"]) < 0.5
                        and abs(above["bbox"][0] - left) < 2 * label["size"]
                        and margin - above["bbox"][2] < label_width
                        and not SENTENCE_END_RE.search(above_text)
                    )
                found[text] = (
                    index == 0,
                    wrapped,
                    label["font"],
                    label["size"],
                    bool(label["flags"] & 16),
                )
        pages.append(found)
    body_font, body_size = max(styles, key=styles.__getitem__, default=("", 0.0))
    return [
        {
            text: LineLayout(
                opens_block, wrapped, font != body_font, abs(size - body_size) >= 0.5, bold
            )
            for text, (opens_block, wrapped, font, size, bold) in found.items()
        }
        for found in pages
    ]


def prepare_pdf(path: Path, render_dir: Path | None, render_scale: float) -> dict[str, Any]:
    try:
        import fitz
    except ImportError as exc:
        raise RuntimeError(
            "PyMuPDF is required for PDF input. Install it with: python -m pip install pymupdf"
        ) from exc

    document = fitz.open(path)
    pages: list[dict[str, Any]] = []
    sections: list[dict[str, Any]] = []

    if render_dir:
        render_dir.mkdir(parents=True, exist_ok=True)

    for index, page in enumerate(document):
        text = clean_text(page.get_text("text"))
        pdf_page = index + 1
        printed_page = printed_page_label(text)
        page_record = {
            "pdf_page": pdf_page,
            "printed_page": printed_page,
            "text": text,
            "character_count": len(text),
        }
        pages.append(page_record)
        sections.extend(heading_candidates(text, pdf_page, printed_page))

        if render_dir:
            matrix = fitz.Matrix(render_scale, render_scale)
            pixmap = page.get_pixmap(matrix=matrix, alpha=False)
            pixmap.save(render_dir / f"page-{pdf_page:03d}.png")

    metadata = {key: value for key, value in document.metadata.items() if value not in (None, "")}
    # The same text flags as `get_text("text")`, so that both give the same lines.
    layouts = label_layouts(document, fitz.TEXTFLAGS_TEXT)
    evidence = evidence_from_pages(
        [{**page, "layout": layout} for page, layout in zip(pages, layouts)]
    )
    return {
        "schema_version": "1.0",
        "source_type": "pdf",
        "source_path": str(path.resolve()),
        "source_sha256": sha256_file(path),
        "metadata": metadata,
        "page_count": document.page_count,
        "pages": pages,
        "sections": sections,
        "evidence_inventory": evidence,
        "rendered_pages_dir": str(render_dir.resolve()) if render_dir else None,
        "extraction": {
            "engine": "PyMuPDF",
            "visual_pages_rendered": bool(render_dir),
            "confidence": "high" if all(page["character_count"] > 50 for page in pages) else "mixed",
        },
    }


def flatten_source_map(data: Any) -> list[dict[str, Any]]:
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]
    if not isinstance(data, dict):
        return []
    for key in ("blocks", "source_blocks", "items", "entries"):
        value = data.get(key)
        if isinstance(value, list):
            return [item for item in value if isinstance(item, dict)]
    return []


def source_map_blocks(data: Any) -> list[dict[str, Any]]:
    """Return the blocks, completed from nature-reader's `equations` list.

    nature-reader may describe a display equation as a block, as an `equations`
    entry, or as both, and its validator joins the two by ID. Join them here
    too: an entry fills what its block leaves empty, and an entry without a
    block becomes a block of its own.
    """
    blocks = flatten_source_map(data)
    equations = data.get("equations") if isinstance(data, dict) else None
    if not isinstance(equations, list):
        return blocks
    pending = {
        item["id"]: item
        for item in equations
        if isinstance(item, dict) and isinstance(item.get("id"), str)
    }
    completed = []
    for block in blocks:
        entry = pending.pop(block["id"], {}) if isinstance(block.get("id"), str) else {}
        missing = {key: value for key, value in entry.items() if block.get(key) in (None, "")}
        completed.append({**block, **missing})
    return completed + list(pending.values())


def page_locator(block: dict[str, Any]) -> tuple[int | None, str, str | None, Any]:
    """Return a verified 1-based page or an explicit missing/invalid state."""
    locator_field: str | None = None
    locator_value: Any = None
    for field in PAGE_LOCATOR_FIELDS:
        if field not in block:
            continue
        value = block[field]
        if value is None or (isinstance(value, str) and not value.strip()):
            if locator_field is None:
                locator_field = field
                locator_value = value
            continue
        locator_field = field
        locator_value = value
        break
    else:
        return None, "missing", locator_field, locator_value

    if isinstance(locator_value, bool):
        return None, "invalid", locator_field, locator_value
    if isinstance(locator_value, int):
        return (
            (locator_value, "verified", locator_field, locator_value)
            if locator_value > 0
            else (None, "invalid", locator_field, locator_value)
        )
    if isinstance(locator_value, float):
        return (
            (int(locator_value), "verified", locator_field, locator_value)
            if locator_value.is_integer() and locator_value > 0
            else (None, "invalid", locator_field, locator_value)
        )
    if isinstance(locator_value, str) and POSITIVE_INTEGER_RE.fullmatch(locator_value.strip()):
        return int(locator_value.strip()), "verified", locator_field, locator_value
    return None, "invalid", locator_field, locator_value


def source_block_text(block: dict[str, Any]) -> str:
    # nature-reader writes `original_text`; its equation blocks carry `latex`
    # instead and keep the printed number in `equation_number`.
    text = (
        block.get("original_text")
        or block.get("original")
        or block.get("source_text")
        or block.get("text")
        or block.get("content")
        or block.get("latex")
        or ""
    )
    text = clean_text(str(text)) if text else ""
    number = block.get("equation_number")
    label = str(number).strip().strip("()").strip() if number is not None else ""
    if label and not text.endswith(f"({label})"):
        # Close the equation with its printed number, as a PDF text layer does.
        text = f"{text} ({label})".strip()
    return text


def unlocated_block_record(
    block: dict[str, Any], index: int, text: str, status: str, field: str | None, value: Any
) -> dict[str, Any]:
    source_id = block.get("id") or block.get("block_id") or f"U{index:03d}"
    return {
        "id": str(source_id),
        "block_type": block.get("type"),
        "section": block.get("section") or block.get("section_title"),
        "text": text,
        "character_count": len(text),
        "locator_status": status,
        "locator_field": field,
        "locator_value": value,
    }


def prepare_source_map(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    grouped: dict[int, list[str]] = defaultdict(list)
    located_units: list[dict[str, Any]] = []
    unlocated_blocks: list[dict[str, Any]] = []
    verified_block_count = 0
    missing_locator_count = 0
    invalid_locator_count = 0

    for index, block in enumerate(source_map_blocks(data), start=1):
        text = source_block_text(block)
        if not text:
            continue
        page_number, locator_status, locator_field, locator_value = page_locator(block)
        if locator_status == "verified" and page_number is not None:
            verified_block_count += 1
            grouped[page_number].append(text)
            located_units.append(
                {
                    "pdf_page": page_number,
                    "printed_page": None,
                    "text": text,
                    "block_type": block.get("type"),
                }
            )
            continue
        if locator_status == "missing":
            missing_locator_count += 1
        else:
            invalid_locator_count += 1
        unlocated_blocks.append(
            unlocated_block_record(
                block, index, text, locator_status, locator_field, locator_value
            )
        )

    pages = [
        {
            "pdf_page": page_number,
            "printed_page": None,
            "text": clean_text("\n".join(grouped[page_number])),
            "character_count": len(clean_text("\n".join(grouped[page_number]))),
        }
        for page_number in sorted(grouped)
    ]
    # A block is a complete structural unit. Reading headings, captions and
    # equations block by block stops a caption from absorbing the next block.
    structure_units = sorted(located_units, key=lambda unit: unit["pdf_page"]) + [
        {
            "pdf_page": None,
            "printed_page": None,
            "text": block["text"],
            "character_count": block["character_count"],
            "block_type": block["block_type"],
        }
        for block in unlocated_blocks
    ]
    sections = [
        heading
        for page in structure_units
        for heading in heading_candidates(page["text"], page["pdf_page"], page["printed_page"])
    ]
    if unlocated_blocks and verified_block_count:
        locator_reliability = "mixed"
    elif unlocated_blocks:
        locator_reliability = "unavailable"
    else:
        locator_reliability = "reliable"
    metadata = data.get("metadata", {}) if isinstance(data, dict) else {}
    if not metadata and isinstance(data, dict) and isinstance(data.get("paper"), dict):
        # nature-reader keeps the title, venue and source details under `paper`.
        metadata = data["paper"]
    return {
        "schema_version": "1.1",
        "source_type": "source_map",
        "source_path": str(path.resolve()),
        "source_sha256": sha256_file(path),
        "metadata": metadata,
        "page_count": len(pages),
        "pages": pages,
        "unlocated_blocks": unlocated_blocks,
        "locator_summary": {
            "verified_page_blocks": verified_block_count,
            "missing_page_locator_blocks": missing_locator_count,
            "invalid_page_locator_blocks": invalid_locator_count,
            "page_locator_reliability": locator_reliability,
        },
        "sections": sections,
        "evidence_inventory": evidence_from_pages(structure_units),
        "rendered_pages_dir": None,
        "extraction": {
            "engine": "source-map-normalizer",
            "visual_pages_rendered": False,
            "confidence": "mixed",
            "page_locator_reliability": locator_reliability,
        },
    }


def validate_bundle(bundle: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    page_count = bundle.get("page_count", 0)
    pages = bundle.get("pages", [])
    metadata = bundle.get("metadata", {})
    inventory = bundle.get("evidence_inventory", {})
    source_type = bundle.get("source_type")
    unlocated_blocks = bundle.get("unlocated_blocks", [])
    locator_summary = bundle.get("locator_summary", {})

    if not isinstance(page_count, int) or page_count < 0:
        errors.append("page_count must be a non-negative integer")
    if not isinstance(pages, list) or len(pages) != page_count:
        errors.append("pages must contain exactly page_count records")
    else:
        located_text_available = any(page.get("character_count", 0) >= 50 for page in pages)
        unlocated_text_available = isinstance(unlocated_blocks, list) and any(
            block.get("character_count", 0) >= 50
            for block in unlocated_blocks
            if isinstance(block, dict)
        )
        if not located_text_available and not unlocated_text_available:
            errors.append("no source block contains enough extractable text")

    if source_type == "pdf" and page_count <= 0:
        errors.append("PDF page_count must be a positive integer")

    if source_type == "source_map":
        if not isinstance(unlocated_blocks, list):
            errors.append("unlocated_blocks must be an array")
        if not isinstance(locator_summary, dict):
            errors.append("locator_summary must be an object")
        else:
            missing_count = locator_summary.get("missing_page_locator_blocks", 0)
            invalid_count = locator_summary.get("invalid_page_locator_blocks", 0)
            if isinstance(missing_count, int) and missing_count > 0:
                warnings.append(
                    f"{missing_count} source block(s) have no page locator; retained in unlocated_blocks"
                )
            if isinstance(invalid_count, int) and invalid_count > 0:
                warnings.append(
                    f"{invalid_count} source block(s) have invalid page locators; retained in unlocated_blocks"
                )

    if not isinstance(metadata, dict) or not metadata.get("title"):
        warnings.append("document title is unavailable")

    if isinstance(inventory, dict):
        evidence_count = sum(
            len(inventory.get(key, []))
            for key in (
                "figures",
                "tables",
                "equations",
                "extended_data",
                "supplementary",
                "other_display_items",
            )
        )
        if evidence_count == 0:
            warnings.append("no figures, tables, or equations were detected")
    else:
        errors.append("evidence_inventory must be an object")

    if errors:
        locator_mode = "source-limited"
    elif source_type == "pdf":
        locator_mode = "page-grounded"
    else:
        locator_mode = "structure-grounded"

    return {
        "status": "invalid" if errors else ("valid_with_warnings" if warnings else "valid"),
        "errors": errors,
        "warnings": warnings,
        "recommended_locator_mode": locator_mode,
        "printed_page_labels_required": False,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Prepare a normalized source bundle from a paper PDF or nature-reader JSON."
    )
    parser.add_argument("input", type=Path, help="Input PDF or source-map JSON.")
    parser.add_argument("--output", type=Path, required=True, help="Output source_bundle.json.")
    parser.add_argument("--render-dir", type=Path, help="Optional directory for rendered PDF pages.")
    parser.add_argument("--render-scale", type=float, default=1.25, help="PDF render scale.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = args.input.resolve()
    if not source.is_file():
        print(f"ERROR: input file does not exist: {source}", file=sys.stderr)
        return 2

    try:
        if source.suffix.lower() == ".pdf":
            bundle = prepare_pdf(source, args.render_dir, args.render_scale)
        elif source.suffix.lower() == ".json":
            bundle = prepare_source_map(source)
        else:
            print("ERROR: input must be a PDF or JSON source map.", file=sys.stderr)
            return 2
    except (RuntimeError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    bundle["validation"] = validate_bundle(bundle)
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8")

    inventory = bundle["evidence_inventory"]
    print(f"Wrote source bundle: {output}")
    print(f"Pages: {bundle['page_count']}")
    print(f"Sections: {len(bundle['sections'])}")
    print(f"Figures: {len(inventory['figures'])}")
    print(f"Tables: {len(inventory['tables'])}")
    print(f"Equations: {len(inventory['equations'])}")
    print(f"Extended Data items: {len(inventory['extended_data'])}")
    print(f"Supplementary items: {len(inventory['supplementary'])}")
    print(f"Other display items: {len(inventory['other_display_items'])}")
    validation = bundle["validation"]
    print(f"Bundle validation: {validation['status']}")
    print(f"Recommended locator mode: {validation['recommended_locator_mode']}")
    for warning in validation["warnings"]:
        print(f"WARNING: {warning}")
    for error in validation["errors"]:
        print(f"ERROR: {error}", file=sys.stderr)
    return 1 if validation["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
