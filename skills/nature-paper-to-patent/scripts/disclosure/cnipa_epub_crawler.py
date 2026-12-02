# -*- coding: utf-8 -*-
"""
CNIPA China Patent Publication Gazette site: http://epub.cnipa.gov.cn/ — searches the
**home page gazette query** form (#indexForm / #searchStr).

Requires **Playwright + Chromium**. To parse in memory without writing HTML to disk, prefer
**`cnipa_epub_search.py`** in this directory; this file focuses on **writing the result-page
HTML** and on the pluggable ``fetch_epub_result_html`` API.

-------------------------------------------------------------------------------
1. Overall flow (one search)
-------------------------------------------------------------------------------
1. Launch Chromium (headless by default; an environment variable switches to headed).
2. Create a browser context with a **desktop Chrome UA**, **zh-CN** locale, and a fixed
   **viewport** (see ``_new_context``), so requests look like an ordinary user's browser.
3. ``page.goto`` the site home page with **wait_until="load"**.
4. **Wait until the home page is searchable**: on arrival the page runs front-end script and
   WAF-style logic, and the ``#searchStr`` input **does not appear** until that clears. This
   implementation **polls the DOM** (every 3 seconds, total governed by
   ``EPUB_WAF_MAX_WAIT_SEC``, default 180s) until ``#searchStr`` exists. A direct requests POST
   is **not** an equivalent substitute for this step.
5. ``page.fill`` writes the keyword into ``#searchStr``, **submits** ``#indexForm`` (rather than
   clicking the button alone), and ``expect_navigation`` waits for the result page to **load**.
6. **Settle** on the result page: try **load** then **networkidle** (ignoring timeouts), then a
   short **fixed sleep**, so the HTML is not grabbed while the list and statistics scripts are
   still running and the DOM is empty or half-built.
7. ``page.content()`` takes the whole page HTML; if it raises mid-navigation, **retry with
   backoff** (``_safe_page_content``) to avoid the race.
8. Parsing is done by **`cnipa_epub_parse.py`** (called from ``search_epub_keyword`` here).

-------------------------------------------------------------------------------
2. Strategy: what it solves and how
-------------------------------------------------------------------------------
- **Why Playwright**: the site renders and risk-checks with **in-browser JavaScript** before it
  exposes the search box; **plain HTTP fetching** usually cannot get a usable home page
  containing ``#searchStr``, or the real result DOM.
- **What "getting through" means here**: purely the **technical** gap between headless
  automation or static scraping and a real visit. Using a **real Chromium engine, waiting for
  JS to finish, and ordinary browser characteristics** (UA, language, viewport) reduces the
  failure rate of submitting immediately on arrival. It does **not** mean circumventing law or
  the site's terms of service; use is limited to lawful searching in support of a disclosure
  prior-art check.
- **Automation signals**: the launch flag ``--disable-blink-features=AutomationControlled``
  reduces how plainly Chromium advertises its **webdriver automation switch** (its effect
  varies as the site changes, and is not guaranteed).
- **Not covered**: image or slider CAPTCHAs, SMS verification, forced login. If the site turns
  any of these on, this script has **no** special handling; try ``PLAYWRIGHT_HEADED=1`` and
  complete it by hand, or switch to **WebSearch** (see
  ``references/disclosure/prior_art_search.md``).

-------------------------------------------------------------------------------
3. Keyword advice
-------------------------------------------------------------------------------
- The gazette home-page search box normally reads **several words** as **all-must-appear
  (AND)**, so many specific words very easily return **zero hits**. **Prefer one word or a very
  short phrase per search**; for broader recall use **`cnipa_epub_search.py`** (which splits on
  whitespace, searches several times, and merges), or change keywords manually across runs.
- This script's command line still takes a single argument string, which may contain spaces.
  With spaces it behaves like one browser submission — semantically still a **whole-sentence
  AND** — which is not the same as splitting into several searches.

-------------------------------------------------------------------------------
Environment variables
-------------------------------------------------------------------------------
  EPUB_WAF_MAX_WAIT_SEC  max seconds to poll for #searchStr, default 180
  PLAYWRIGHT_HEADED        set to 1 to run headed Chromium
  EPUB_RESULT_HTML         full path for the result-page HTML; defaults to
                           scripts/disclosure/_last_result_YYYYMMDDHHmmss.html
"""
from __future__ import annotations

import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")
from datetime import datetime
from pathlib import Path
from typing import Callable

from playwright.sync_api import Browser, BrowserContext, Error, Page, Playwright, sync_playwright

from cnipa_epub_parse import EpubSearchHit, hits_to_jsonable, parse_search_result_html


def _ensure_utf8_stdio() -> None:
    """Avoid mangled CJK JSON in a Windows terminal (same as cnipa_epub_search.py)."""
    for stream in (sys.stdout, sys.stderr):
        try:
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError, TypeError):
            pass


EPUB_BASE = "http://epub.cnipa.gov.cn/"
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)


def _max_wait_sec() -> float:
    return float(os.environ.get("EPUB_WAF_MAX_WAIT_SEC", "180"))


def _headed() -> bool:
    return os.environ.get("PLAYWRIGHT_HEADED", "").strip() in ("1", "true", "yes")


def default_result_html_path() -> Path:
    ts = datetime.now().strftime("%Y%m%d%H%M%S")
    return Path(__file__).resolve().parent / f"_last_result_{ts}.html"


def wait_for_epub_home_ready(page: Page, *, max_wait_sec: float | None = None) -> None:
    limit = max_wait_sec if max_wait_sec is not None else _max_wait_sec()
    page.goto(EPUB_BASE, wait_until="load", timeout=120_000)
    elapsed = 0.0
    step = 3.0
    while elapsed < limit:
        page.wait_for_timeout(int(step * 1000))
        elapsed += step
        if page.query_selector("#searchStr"):
            return
    raise TimeoutError(
        f"search box #searchStr did not appear within {limit}s; raise EPUB_WAF_MAX_WAIT_SEC or set PLAYWRIGHT_HEADED=1"
    )


def _wait_result_page_settled(page: Page) -> None:
    try:
        page.wait_for_load_state("load", timeout=30_000)
    except Exception:
        pass
    try:
        page.wait_for_load_state("networkidle", timeout=25_000)
    except Exception:
        pass
    page.wait_for_timeout(800)


def _safe_page_content(page: Page, *, max_attempts: int = 10) -> str:
    last_err: Exception | None = None
    for i in range(max_attempts):
        try:
            return page.content()
        except Error as e:
            msg = str(e).lower()
            last_err = e
            if "navigating" not in msg and "changing" not in msg:
                raise
            try:
                page.wait_for_load_state("load", timeout=20_000)
            except Exception:
                pass
            page.wait_for_timeout(400 + 200 * i)
    if last_err:
        raise last_err
    raise RuntimeError("_safe_page_content: no content returned")


def submit_index_search(page: Page, keyword: str) -> None:
    page.fill("#searchStr", keyword)
    with page.expect_navigation(timeout=120_000, wait_until="load"):
        form = page.query_selector("#indexForm")
        if form:
            form.evaluate("el => el.submit()")
        else:
            page.evaluate(
                """() => {
                const f = document.getElementById('indexForm');
                if (f) f.submit();
            }"""
            )
    _wait_result_page_settled(page)


def fetch_epub_result_html(
    keyword: str,
    *,
    playwright_factory: Callable[[], Playwright] | None = None,
) -> str:
    """
    Fetch the search-result page HTML only; this function does no parsing.
    Parse with ``cnipa_epub_parse.parse_search_result_html(html)``.
    """
    pw_gen = playwright_factory or sync_playwright
    with pw_gen() as p:
        browser = _launch_browser(p)
        context = _new_context(browser)
        try:
            page = context.new_page()
            wait_for_epub_home_ready(page)
            submit_index_search(page, keyword)
            return _safe_page_content(page)
        finally:
            context.close()
            browser.close()


def search_epub_keyword(
    keyword: str,
    *,
    playwright_factory: Callable[[], Playwright] | None = None,
) -> tuple[str, list[EpubSearchHit]]:
    html = fetch_epub_result_html(keyword, playwright_factory=playwright_factory)
    return html, parse_search_result_html(html)


def search_epub_keyword_with_page(
    page: Page,
    keyword: str,
) -> tuple[str, list[EpubSearchHit]]:
    wait_for_epub_home_ready(page)
    submit_index_search(page, keyword)
    html = _safe_page_content(page)
    return html, parse_search_result_html(html)


def _launch_browser(p: Playwright) -> Browser:
    return p.chromium.launch(
        headless=not _headed(),
        args=[
            "--disable-blink-features=AutomationControlled",
            "--no-sandbox",
        ],
    )


def _new_context(browser: Browser) -> BrowserContext:
    return browser.new_context(
        user_agent=DEFAULT_USER_AGENT,
        locale="zh-CN",
        viewport={"width": 1280, "height": 900},
    )


def _dump_home_debug() -> None:
    """Debug helper: fetch the home page only and save the HTML once it is searchable."""
    out = Path(__file__).resolve().parent / "_last_home.html"
    with sync_playwright() as p:
        browser = _launch_browser(p)
        context = _new_context(browser)
        page = context.new_page()
        try:
            wait_for_epub_home_ready(page)
            out.write_text(page.content(), encoding="utf-8")
            print("saved:", out)
        finally:
            context.close()
            browser.close()


if __name__ == "__main__":
    _ensure_utf8_stdio()
    argv = [a for a in sys.argv[1:] if a.strip()]
    if argv and argv[0] in ("--dump-home", "-d"):
        _dump_home_debug()
        sys.exit(0)
    # Default search term "\u6279\u5904\u7406" ("batch processing"); the gazette expects Chinese terms
    kw = (argv[0] if argv else "\u6279\u5904\u7406").strip()
    try:
        out_html, hits = search_epub_keyword(kw)
    except Exception as e:
        print("CNIPA_EPUB_ERROR:", e, file=sys.stderr)
        sys.exit(1)
    out_path = Path(
        os.environ.get("EPUB_RESULT_HTML", "").strip() or default_result_html_path()
    )
    out_path = out_path.expanduser().resolve()
    out_path.write_text(out_html, encoding="utf-8")
    print(
        "result page length",
        len(out_html),
        "parsed entries",
        len(hits),
        file=sys.stderr,
        flush=True,
    )
    print("result page HTML saved:", out_path, file=sys.stderr, flush=True)
    print(
        "EPUB_HITS_JSON:",
        json.dumps(hits_to_jsonable(hits), ensure_ascii=False),
        flush=True,
    )
