#!/usr/bin/env python3
"""Map explicitly selected reference paragraphs to md-to-word format rules.

Run with the Python environment containing md-to-word-docx. Paragraph and run
indices are zero-based and come from ``inspect``; no semantic role is guessed.
"""
from __future__ import annotations

import argparse
import json
from copy import deepcopy
from pathlib import Path

from lxml import etree
from md_to_word.spec.constants import ROW_NAME_EN, STYLE_CN, STYLE_EN, STYLE_MAP
from md_to_word.template.extractor import Ref, _build_draft, clauses_for, q

# The engine separates a role name from its rules with a full-width colon, and the names in a
# list with an ideographic comma.
FULL_WIDTH_COLON = chr(0xFF1A)
IDEOGRAPHIC_COMMA = chr(0x3001)


def paragraphs(ref):
    root = etree.fromstring(ref.parts["word/document.xml"])
    return root.findall(f'.//{q("body")}//{q("p")}')


def text(node):
    return "".join(node.itertext(q("t")))


def style_id(properties, tag):
    item = properties.find(q(tag)) if properties is not None else None
    return item.get(q("val"), "") if item is not None else ""


def default_style(ref):
    return next((sid for sid, node in ref.by_id.items()
                 if node.get(q("type")) == "paragraph"
                 and node.get(q("default")) in {"1", "true"}), "")


def style_chain(ref, sid):
    """Normalize every basedOn hop, including custom mixed-case style IDs."""
    chain, seen = [], set()
    while sid:
        sid = sid.replace(" ", "").lower()
        if sid in seen or sid not in ref.by_id:
            break
        seen.add(sid)
        node = ref.by_id[sid]
        chain.append(node)
        sid = style_id(node, "basedOn")
    return chain


def inspect_reference(source):
    ref = Ref(source, lang="en")
    names = {sid: (node.find(q("name")).get(q("val"))
                   if node.find(q("name")) is not None else sid)
             for sid, node in ref.by_id.items()}
    samples = []
    for index, paragraph in enumerate(paragraphs(ref)):
        sid = style_id(paragraph.find(q("pPr")), "pStyle") or default_style(ref)
        runs = [{"run": i, "text": text(run),
                 "style": style_id(run.find(q("rPr")), "rStyle")}
                for i, run in enumerate(paragraph.iter(q("r")))]
        samples.append({"paragraph": index, "text": text(paragraph), "style": sid,
                        "style_name": names.get(sid.replace(" ", "").lower(), sid),
                        "in_table": any(a.tag == q("tc") for a in paragraph.iterancestors()),
                        "runs": runs})
    return {"source": str(source.resolve()), "index_base": 0,
            "roles": sorted(name for name in STYLE_MAP if name.isascii()), "paragraphs": samples}


def merge_properties(target, source, *, style_toggles=False):
    """Merge properties; style b/i toggle, while defaults/direct values assign."""
    if source is None:
        return
    # An explicit font name supersedes a theme reference for that slot.
    groups = {q("rFonts"): [("ascii", "asciiTheme"), ("hAnsi", "hAnsiTheme"),
                             ("eastAsia", "eastAsiaTheme"), ("cs", "cstheme")],
              q("spacing"): [("before", "beforeLines"), ("after", "afterLines")],
              q("ind"): [("firstLine", "firstLineChars", "hanging", "hangingChars"),
                          ("left", "leftChars"), ("right", "rightChars")]}
    for group in groups.get(source.tag, []):
        if any(q(key) in source.attrib for key in group):
            for key in group:
                target.attrib.pop(q(key), None)
    target.attrib.update(source.attrib)
    for item in source:
        existing = target.find(item.tag)
        if target.tag == q("rPr") and item.tag in {q("b"), q("i")}:
            enabled = item.get(q("val"), "1") not in {"0", "false", "off"}
            if style_toggles:
                inherited = existing is not None and existing.get(q("val"), "1") not in {"0", "false", "off"}
                enabled = inherited != enabled
            if existing is None:
                existing = etree.SubElement(target, item.tag)
            existing.attrib.clear()
            existing.set(q("val"), "1" if enabled else "0")
            continue
        if existing is None:
            target.append(deepcopy(item))
        elif item.tag == q("tabs"):
            target.replace(existing, deepcopy(item))
        else:
            merge_properties(existing, item, style_toggles=style_toggles)


def sample_style(ref, paragraph, run):
    synthetic = etree.Element(q("style"))
    ppr, rpr = etree.SubElement(synthetic, q("pPr")), etree.SubElement(synthetic, q("rPr"))
    defaults = ref.doc_defaults
    if defaults is not None:
        merge_properties(ppr, defaults.find(f'{q("pPrDefault")}/{q("pPr")}'))
        merge_properties(rpr, defaults.find(f'{q("rPrDefault")}/{q("rPr")}'))
    direct_p = paragraph.find(q("pPr"))
    sid = style_id(direct_p, "pStyle") or default_style(ref)
    for node in reversed(style_chain(ref, sid)):
        merge_properties(ppr, node.find(q("pPr")))
        merge_properties(rpr, node.find(q("rPr")), style_toggles=True)
    merge_properties(ppr, direct_p)
    direct_r = run.find(q("rPr"))
    for node in reversed(style_chain(ref, style_id(direct_r, "rStyle"))):
        merge_properties(rpr, node.find(q("rPr")), style_toggles=True)
    merge_properties(rpr, direct_r)
    return synthetic


# Words of the engine that can reach the comment lines of a draft. They are written as escapes
# because this fork holds no Chinese text; the comment beside each gives its meaning.
HEADER_ROW_CN = "\u8868\u5934\u884c"  # "table header row"
PAPER_CN = "\u7eb8\u5f20"  # "paper"
NOT_A4_OR_LETTER_CN = "\uff08\u4e0d\u662f A4/Letter\uff09"  # "(not A4/Letter)"
ENGINE_NOTES_EN = {
    # "reading the style of the first (header) row failed"
    "\u7b2c\u4e00\u884c\uff08\u8868\u5934\uff09\u6837\u5f0f\u8bfb\u53d6\u5931\u8d25":
        "the style of the first (header) row could not be read",
    # "sectPr not found, the page setup cannot be read"
    "\u627e\u4e0d\u5230 sectPr\uff0c\u9875\u9762\u8bbe\u7f6e\u8bfb\u4e0d\u51fa\u6765":
        "no sectPr found, so the page setup could not be read",
}
UNTRANSLATED_NOTE = "# (an engine note could not be put into English and was left out; check the reference by hand)"


def english_role(name):
    """Return the English name of a role or table row, whichever of the engine's spellings is given."""
    if name == HEADER_ROW_CN:
        return "Table Header Row"
    return STYLE_EN.get(STYLE_MAP.get(name, name), ROW_NAME_EN.get(name, name))


def has_cjk(text):
    """Code points from U+2E80 up are CJK scripts and full-width forms."""
    return any(ord(char) >= 0x2E80 for char in text)


def english_comment(line):
    """Put one comment line of the engine into English; a line that resists is replaced, never passed on."""
    line = line.replace(IDEOGRAPHIC_COMMA, ", ")
    note = line[1:].strip()
    if note in ENGINE_NOTES_EN:
        return "# " + ENGINE_NOTES_EN[note]
    if line.startswith("# ") and FULL_WIDTH_COLON in line:
        name, note = line[2:].split(FULL_WIDTH_COLON, 1)
        if name == PAPER_CN and note.endswith(NOT_A4_OR_LETTER_CN):
            return f"# Paper: {note[:-len(NOT_A4_OR_LETTER_CN)]} (neither A4 nor Letter)"
        line = f"# {english_role(name)}: {ENGINE_NOTES_EN.get(note, note)}"
    return UNTRANSLATED_NOTE if has_cjk(line) else line


def english_comments(lines, source):
    """Put the comment lines of a draft into English; rule lines are left as the engine wrote them.

    The engine writes the rules of a draft in its own Chinese rule words whatever the message
    language, and it reads them back as they are. Its comments are for a person: two banner lines
    at the top, and the points to confirm, most of them headed by a role name and a full-width
    colon. No comment leaves this function with Chinese text in it.
    """
    body = list(lines)
    banner = 0
    while banner < 2 and banner < len(body) and body[banner].startswith("#") and has_cjk(body[banner]):
        banner += 1
    rewritten = [f"# Draft read from {source.name} by md-to-word-template; check every line.",
                 f"# Source: {source.name}"]
    for line in body[banner:]:
        rewritten.append(english_comment(line) if line.startswith("#") else line)
    return rewritten


def build_reference(source, mapping):
    ref = Ref(source, lang="en")
    blocks = paragraphs(ref)
    selected = []
    if not isinstance(mapping, dict) or not mapping:
        raise ValueError("Role map must be a nonempty object")
    for role, sample in mapping.items():
        if role not in STYLE_MAP:
            raise ValueError(f"Use a supported role from inspect: {role}")
        label = english_role(role)
        role = STYLE_CN[STYLE_MAP[role]]
        pi, ri = sample["paragraph"], sample["run"]
        if type(pi) is not int or type(ri) is not int or pi < 0 or ri < 0:
            raise ValueError(f"{label}: indices must be nonnegative integers")
        if pi >= len(blocks):
            raise ValueError(f"{label}: paragraph index out of range")
        runs = list(blocks[pi].iter(q("r")))
        if ri >= len(runs) or not text(runs[ri]).strip():
            raise ValueError(f"{label}: select an existing run containing sample text")
        sid = STYLE_MAP[role].replace(" ", "").lower()
        # A private entry leaves the original reference style chains intact.
        synthetic_id = "_sample_" + sid
        ref.by_id[synthetic_id] = sample_style(ref, blocks[pi], runs[ri])
        if sid in ref.base_borders:
            ref.base_borders.add(synthetic_id)
        clauses, notes, _ = clauses_for(ref, synthetic_id)
        selected.append((role, label, pi, ri, sid, synthetic_id, clauses, notes))
    # Resolve every sample against the original styles before replacing entries.
    for _, _, _, _, sid, synthetic_id, _, _ in selected:
        ref.by_id[sid] = ref.by_id[synthetic_id]
    draft, _, _ = _build_draft(ref, "en")
    lines, additions, doubts = draft.splitlines(), [], []
    for role, label, pi, ri, _, _, clauses, notes in selected:
        aliases = {name for name, word in STYLE_MAP.items() if word == STYLE_MAP[role]}
        # The requirements file separates a role name from its clauses with a full-width colon.
        lines = [line for line in lines
                 if line.split(FULL_WIDTH_COLON, 1)[0] not in aliases
                 and not any(line.startswith(f"# {name}{FULL_WIDTH_COLON}") for name in aliases)]
        additions += [f"# {label} source: {source.name}; paragraph={pi}; run={ri}",
                      f"{role}{FULL_WIDTH_COLON}" + " ".join(clauses)]
        doubts += [f"# {label}: {note}" for note in notes]
    lines = english_comments(lines, source)
    # Mapped rules precede the remaining engine-generated review notes.
    split = next((i for i, line in enumerate(lines) if line.startswith("# ──")), len(lines))
    lines[split:split] = additions + [""]
    if doubts:
        lines += ["", "# ── Mapped samples to confirm ──"] + doubts
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("inspect", "build"):
        sub = commands.add_parser(command)
        sub.add_argument("reference", type=Path)
        sub.add_argument("-o", "--output", type=Path, required=True)
        if command == "build":
            sub.add_argument("--map", dest="mapping", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "inspect":
            result = json.dumps(inspect_reference(args.reference), ensure_ascii=False, indent=2) + "\n"
        else:
            mapping = json.loads(args.mapping.read_text(encoding="utf-8-sig"))
            result = build_reference(args.reference, mapping)
        if args.output.resolve() == args.reference.resolve():
            raise ValueError("Output must differ from the reference document")
        args.output.write_text(result, encoding="utf-8")
    except (ValueError, OSError, KeyError, etree.XMLSyntaxError) as exc:
        parser.exit(1, f"reference_layout: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
