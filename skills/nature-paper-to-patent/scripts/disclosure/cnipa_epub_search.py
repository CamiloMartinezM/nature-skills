# -*- coding: utf-8 -*-
"""
CNIPA gazette search and parse in one step: the result-page HTML is held in memory and
**never written to disk by default**.

Internally it calls ``cnipa_epub_crawler.search_epub_keyword`` (equivalent to
``fetch_epub_result_html`` followed by
``parse_search_result_html``).

**Output contract** (easy for an agent to consume, and hard to misread as a miss):

- **stdout**: **exactly one line**, ``EPUB_HITS_JSON:`` plus a JSON array (UTF-8, including
  Chinese titles and ``abstract`` values).
- **stderr**: ``EPUB_MERGE:``, ``EPUB_NOTE:``, and ``EPUB_HINT:`` are **ASCII**, so PowerShell is
  less likely to treat
  a CJK stderr line as a ``NativeCommandError``, and merging streams with ``2>&1`` is less
  likely to mangle encoding. The stdout JSON is still UTF-8. Streams are ``reconfigure``d to
  UTF-8 at startup.

**Term splitting (whitespace only)**: every command-line argument is split on **Python
whitespace rules** (`str.split()`), each segment is queried separately, and the results are
deduplicated by publication number. This script does **not** tokenize or segment long Chinese
text — **the semantically meaningful, highly relevant search units must be decided before the
agent assembles the Bash command** (see "CNIPA search terms" in
``references/disclosure/prior_art_search.md``).
To submit **one whole sentence** to the gazette (a site-side AND), use
``cnipa_epub_crawler.py`` with a single sentence instead.

Requires: pip install -r scripts/disclosure/requirements-cnipa.txt && python -m playwright install chromium

Usage:

  python scripts/disclosure/cnipa_epub_search.py <term>
  python scripts/disclosure/cnipa_epub_search.py "phrase with spaces"
  python scripts/disclosure/cnipa_epub_search.py <term1> <term2> <term3>

At least one non-empty search term is **required**; there is **no default**.

To save the result-page HTML to disk, use ``cnipa_epub_crawler.py``. To parse an HTML file you
already have, use ``cnipa_epub_parse.py``.

Environment variables: the same as ``cnipa_epub_crawler.py`` (``EPUB_WAF_MAX_WAIT_SEC``,
``PLAYWRIGHT_HEADED``, and so on).
"""
from __future__ import annotations

import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

_MAX_TERMS = 8


def _ensure_utf8_stdio() -> None:
    """Force stdout/stderr to UTF-8 (notably on Windows), so a mangled CJK JSON line in the
    terminal is not mistaken for a failed search."""
    for stream in (sys.stdout, sys.stderr):
        try:
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError, TypeError):
            pass


def _terms_from_argv(argv: list[str]) -> list[str]:
    """Split every argv fragment on whitespace (like str.split; runs of spaces are one separator)."""
    terms: list[str] = []
    for a in argv:
        for part in (a or "").split():
            p = part.strip()
            if p:
                terms.append(p)
    return terms


def _dedupe_hits(hits_lists: list) -> list:
    from cnipa_epub_parse import EpubSearchHit

    seen: set[str] = set()
    out: list[EpubSearchHit] = []
    for hits in hits_lists:
        for h in hits:
            key = h.pub_number or h.link or (h.title or "")[:120]
            if key in seen:
                continue
            seen.add(key)
            out.append(h)
    return out


def _usage() -> None:
    print("usage: python scripts/disclosure/cnipa_epub_search.py <term> [more terms...]", file=sys.stderr)
    print(
        "whitespace splits to multiple terms; one Playwright run per term; merge by pub_number.",
        file=sys.stderr,
    )
    print(
        'example: python scripts/disclosure/cnipa_epub_search.py "batch <Chinese term for scheduling> <Chinese term for heterogeneous>"',
        file=sys.stderr,
    )


def main(argv: list[str] | None = None) -> int:
    _ensure_utf8_stdio()
    argv = argv if argv is not None else sys.argv[1:]
    terms = _terms_from_argv(argv)
    if not terms:
        _usage()
        return 2
    if len(terms) > _MAX_TERMS:
        print(
            "ERROR: too many terms after split (%d > %d); shorten or run in batches."
            % (len(terms), _MAX_TERMS),
            file=sys.stderr,
        )
        return 2

    os.environ.setdefault("EPUB_WAF_MAX_WAIT_SEC", "180")

    try:
        import playwright  # noqa: F401
    except ImportError:
        print(
            "ERROR: pip install -r scripts/disclosure/requirements-cnipa.txt && python -m playwright install chromium",
            file=sys.stderr,
        )
        return 1

    from cnipa_epub_crawler import search_epub_keyword
    from cnipa_epub_parse import hits_to_jsonable

    multi = len(terms) > 1
    last_html = ""
    all_batches: list = []

    try:
        for kw in terms:
            html, hits = search_epub_keyword(kw)
            last_html = html
            all_batches.append(hits)
    except Exception as e:
        print("CNIPA_EPUB_ERROR:", e, file=sys.stderr)
        return 1

    if multi:
        hits = _dedupe_hits(all_batches)
        print(
            "EPUB_MERGE: terms=%d merged_hits=%d" % (len(terms), len(hits)),
            file=sys.stderr,
            flush=True,
        )
    else:
        hits = all_batches[0]

    if not hits and last_html and len(last_html) < 20_000:
        if multi:
            print(
                "EPUB_HINT: 0 hits after multi-term run; try broader terms or WebSearch (prior_art_search.md)",
                file=sys.stderr,
                flush=True,
            )
        else:
            print(
                "EPUB_HINT: 0 hits; try more terms (space-separated) or WebSearch",
                file=sys.stderr,
                flush=True,
            )

    print(
        "EPUB_NOTE: html_bytes=%d disk=0" % len(last_html),
        file=sys.stderr,
        flush=True,
    )
    # This is the only line written to stdout, so a pipeline or agent can parse it reliably.
    # Do not mix in multi-line text: that is what gets misread as a miss.
    print(
        "EPUB_HITS_JSON:",
        json.dumps(hits_to_jsonable(hits), ensure_ascii=False),
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
