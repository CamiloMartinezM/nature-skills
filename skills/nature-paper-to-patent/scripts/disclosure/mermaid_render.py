#!/usr/bin/env python3
"""
Convert **mermaid** fences and (by default) **LaTeX formulas** in Markdown to PNG, write
the finalized `.md`, and generate Word by default.

**Formulas**: by default it first calls **`math_render.py`** from this directory
(``matplotlib``; ``--no-math`` skips it). **Mermaid** fences render to PNG block by block,
**keeping** the `` ```mermaid `` … `` ``` `` source and appending an HTML comment
``<!-- ![diagram](relative-path) -->`` (hidden in preview) so ``md_to_docx.py`` can embed
the image in Word (Word embeds **only** the PNG, never the mermaid code block).

The **mermaid rendering backend (``mmdc``)** is detected in this order; see ``_find_mmdc_invocation``:
1. ``scripts/disclosure/node_modules`` (``npm install`` of the official ``@mermaid-js/mermaid-cli``);
2. **``mmdc`` on PATH** (usually from ``npm install -g @mermaid-js/mermaid-cli``);
3. **Node.js + npx** fetching ``@mermaid-js/mermaid-cli`` on the fly (when nothing is installed locally).

The disclosure's **3.2 block diagram** and **3.4 flowchart** both use fenced mermaid;
**never** ASCII text-and-arrow flowcharts or block diagrams.

**Fallback**: when ``mmdc`` fails on one fence it **does not abort** — that block **keeps**
its original `` ```mermaid `` … `` ``` `` fence while the rest render normally. The .md is
still written and ``md_to_docx.py`` is **still attempted** (a failed block appears in Word
as a code block).

**Sharpness**: by default it passes ``mmdc`` a large viewport (``-w`` / ``-H``) and ``-s 2``
(Puppeteer pixel density), so the PNG stays crisp when embedded at about 5.5 inches wide in
Word. Push it further with ``--mmdc-scale 3`` and similar (larger files).

Usage:
  python scripts/disclosure/mermaid_render.py -i draft.md -o disclosure.md
  # Generates disclosure.docx in the same directory by default; on failure stderr prints
  # a copyable md_to_docx command
  python scripts/disclosure/mermaid_render.py -i draft.md -o out/disclosure.md --docx out/custom.docx
  python scripts/disclosure/mermaid_render.py -i draft.md -o disclosure.md --no-docx   # Markdown only

After writing the .md it calls ``md_to_docx.py`` **by default**. A Word failure does not
fail the process (exit code 0); it prints the manual conversion command instead.
"""
from __future__ import annotations

import argparse
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def _local_mmdc() -> tuple[list[str], bool] | None:
    """After ``npm install`` in ``scripts/disclosure/``, use ``node_modules/.bin/mmdc`` and avoid an npx fetch each run."""
    here = Path(__file__).resolve().parent
    if sys.platform == "win32":
        cand = here / "node_modules" / ".bin" / "mmdc.cmd"
    else:
        cand = here / "node_modules" / ".bin" / "mmdc"
    if cand.is_file():
        return [str(cand)], False
    return None


def _find_mmdc_invocation() -> tuple[list[str], bool]:
    """
    Returns (argv prefix, use_shell).
    On Windows npx is usually a .ps1 with no standalone .exe, so ``npx ...`` needs shell=True.
    ``mmdc`` on PATH is normally the official CLI installed globally through npm.
    """
    local = _local_mmdc()
    if local:
        return local
    mmdc = shutil.which("mmdc")
    if mmdc and Path(mmdc).suffix.lower() not in (".ps1",):
        return [mmdc], False
    if sys.platform == "win32":
        return ["npx", "-y", "@mermaid-js/mermaid-cli", "mmdc"], True
    return ["npx", "-y", "@mermaid-js/mermaid-cli", "mmdc"], False


def _mmdc_extra_args(
    *,
    scale: float,
    width: int,
    height: int,
) -> list[str]:
    """Resolution arguments for mmdc (-s is the Puppeteer deviceScaleFactor, which dominates PNG sharpness)."""
    return [
        "-s",
        str(scale),
        "-w",
        str(width),
        "-H",
        str(height),
    ]


def _render_one_mermaid(
    mermaid_source: str,
    png_path: Path,
    mmdc_base: list[str],
    *,
    use_shell: bool,
    scale: float,
    width: int,
    height: int,
) -> None:
    png_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".mmd",
        delete=False,
        encoding="utf-8",
    ) as tmp:
        tmp.write(mermaid_source.strip() + "\n")
        tmp_path = Path(tmp.name)
    try:
        extra = _mmdc_extra_args(scale=scale, width=width, height=height)
        if use_shell:
            parts = [
                *mmdc_base,
                "-i",
                str(tmp_path),
                "-o",
                str(png_path),
                "-b",
                "white",
                *extra,
            ]
            cmd = " ".join(shlex.quote(p) for p in parts)
            r = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=180,
            )
        else:
            cmd = [
                *mmdc_base,
                "-i",
                str(tmp_path),
                "-o",
                str(png_path),
                "-b",
                "white",
                *extra,
            ]
            r = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=180,
            )
        if r.returncode != 0:
            err = (r.stderr or r.stdout or "").strip()
            raise RuntimeError(f"mmdc failed (exit {r.returncode}): {err[:2000]}")
    finally:
        try:
            tmp_path.unlink(missing_ok=True)
        except OSError:
            pass


_MMD_START = re.compile(r"^```mermaid\s*$", re.IGNORECASE)
_MMD_END = re.compile(r"^```\s*$")
_MERMAID_HIDDEN_COMMENT_RE = re.compile(
    r"<!--\s*!\[([^\]]*)\]\(([^)]+)\)\s*-->"
)


def _is_mermaid_figure_comment(alt: str, src: str) -> bool:
    s = src.strip().replace("\\", "/")
    if "mermaid_figures" in s:
        return True
    a = alt.strip()
    return a.startswith("diagram")


def render_markdown_mermaid(
    md_text: str,
    *,
    out_md_path: Path,
    assets_rel: str,
    mmdc_scale: float = 2.0,
    mmdc_width: int = 1400,
    mmdc_height: int = 1050,
) -> tuple[str, int, int]:
    """
    Returns (new markdown, blocks converted to PNG, blocks that failed and kept their fence).
    Assets go to out_md_path.parent / assets_rel.
    A failed block is written back unchanged as `` ```mermaid `` … `` ``` `` without raising.
    A successful block is written back as its fenced source followed by
    ``<!-- ![diagram](…) -->`` (the same way ``math_render`` keeps the LaTeX source).
    A fence already followed by a diagram comment counts as processed and is skipped, so the
    script is safe to re-run.
    """
    lines = md_text.splitlines(keepends=True)
    out: list[str] = []
    i = 0
    ok = 0
    failed = 0
    block_idx = 0
    assets_dir = out_md_path.parent / assets_rel
    mmdc_base, use_shell = _find_mmdc_invocation()

    while i < len(lines):
        line = lines[i]
        if _MMD_START.match(line):
            fence_open = line
            i += 1
            body: list[str] = []
            while i < len(lines) and not _MMD_END.match(lines[i]):
                body.append(lines[i])
                i += 1
            closing = lines[i] if i < len(lines) else "```\n"
            if i < len(lines):
                i += 1

            # Already finalized: fence plus diagram comment, so do not re-render
            j = i
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j < len(lines):
                cm = _MERMAID_HIDDEN_COMMENT_RE.match(lines[j].strip())
                if cm and _is_mermaid_figure_comment(cm.group(1), cm.group(2)):
                    out.append(fence_open)
                    out.extend(body)
                    if not closing.endswith("\n"):
                        closing = closing + "\n"
                    out.append(closing)
                    while i < j:
                        out.append(lines[i])
                        i += 1
                    out.append(lines[i])
                    i += 1
                    ok += 1
                    continue

            block_idx += 1
            fname = f"fig_{ok + 1:03d}.png"
            png_path = assets_dir / fname
            try:
                _render_one_mermaid(
                    "".join(body),
                    png_path,
                    mmdc_base,
                    use_shell=use_shell,
                    scale=mmdc_scale,
                    width=mmdc_width,
                    height=mmdc_height,
                )
            except Exception as e:
                failed += 1
                print(
                    f"[mermaid_render] mermaid fence {block_idx} failed to render (source kept): {e}",
                    file=sys.stderr,
                )
                out.append(fence_open)
                out.extend(body)
                if not closing.endswith("\n"):
                    closing = closing + "\n"
                out.append(closing)
                continue
            ok += 1
            rel = f"{assets_rel.strip('/')}/{fname}".replace("\\", "/")
            out.append(fence_open)
            out.extend(body)
            if not closing.endswith("\n"):
                closing = closing + "\n"
            out.append(closing)
            out.append(f"<!-- ![diagram {ok}]({rel}) -->\n")
            continue
        out.append(line)
        i += 1

    return "".join(out), ok, failed


def _print_manual_docx_hint(out_md: Path, docx_out: Path, base_dir: Path, md_script: Path) -> None:
    print(
        "tip: convert the Markdown above to Word manually (needs pip install -r requirements.txt):",
        file=sys.stderr,
    )
    if md_script.is_file():
        parts = [
            sys.executable,
            str(md_script),
            "-i",
            str(out_md),
            "-o",
            str(docx_out),
            "--base-dir",
            str(base_dir),
        ]
        print("  " + " ".join(shlex.quote(p) for p in parts), file=sys.stderr)
    else:
        print(
            "  python scripts/disclosure/md_to_docx.py -i <the .md above> -o <output.docx> --base-dir <the .md directory>",
            file=sys.stderr,
        )


def try_write_docx(out_md: Path, docx_out: Path) -> bool:
    """
    Call md_to_docx.py from this directory. Returns True on success; on failure it prints a
    warning plus the manual command and returns False.
    """
    tools_dir = Path(__file__).resolve().parent
    md_script = tools_dir / "md_to_docx.py"
    base_dir = out_md.parent
    docx_out.parent.mkdir(parents=True, exist_ok=True)

    if not md_script.is_file():
        print("warning: md_to_docx.py not found; skipping Word.", file=sys.stderr)
        _print_manual_docx_hint(out_md, docx_out, base_dir, md_script)
        return False

    cmd = [
        sys.executable,
        str(md_script),
        "-i",
        str(out_md),
        "-o",
        str(docx_out),
        "--base-dir",
        str(base_dir),
    ]
    try:
        r = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300,
        )
    except subprocess.TimeoutExpired:
        print("warning: Word generation timed out (300s).", file=sys.stderr)
        _print_manual_docx_hint(out_md, docx_out, base_dir, md_script)
        return False
    except OSError as e:
        print(f"warning: could not start md_to_docx: {e}", file=sys.stderr)
        _print_manual_docx_hint(out_md, docx_out, base_dir, md_script)
        return False

    if r.returncode != 0:
        print(f"warning: md_to_docx failed (exit code {r.returncode}).", file=sys.stderr)
        err = (r.stderr or r.stdout or "").strip()
        if err:
            print(err[:2000], file=sys.stderr)
        _print_manual_docx_hint(out_md, docx_out, base_dir, md_script)
        return False

    print(f"wrote Word: {docx_out}", file=sys.stderr)
    return True


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="mermaid fences in Markdown -> PNG, then a matching Word file by default"
    )
    p.add_argument("-i", "--input", required=True, type=Path, help="input .md containing mermaid fences")
    p.add_argument("-o", "--output", required=True, type=Path, help="output .md (with image references)")
    p.add_argument(
        "--assets-dir",
        default="mermaid_figures",
        help="subdirectory for the generated mermaid PNGs (default mermaid_figures)",
    )
    p.add_argument(
        "--docx",
        type=Path,
        default=None,
        metavar="PATH",
        help="output .docx path (defaults to the -o main filename with a .docx extension)",
    )
    p.add_argument(
        "--no-docx",
        action="store_true",
        help="skip Word and emit only the Markdown with image references",
    )
    p.add_argument(
        "--no-math",
        action="store_true",
        help="do not render LaTeX formulas (by default math_render runs before mermaid)",
    )
    p.add_argument(
        "--math-assets-dir",
        default="math_figures",
        help="subdirectory for formula PNGs, relative to the -o output .md (default math_figures)",
    )
    p.add_argument(
        "--mmdc-scale",
        type=float,
        default=2.0,
        metavar="N",
        help="mmdc -s: Puppeteer scale (default 2, about 2x pixel density; higher is sharper but larger)",
    )
    p.add_argument(
        "--mmdc-width",
        type=int,
        default=1400,
        metavar="PX",
        help="mmdc -w: render viewport width in pixels (default 1400, so a complex flowchart is not clipped)",
    )
    p.add_argument(
        "--mmdc-height",
        type=int,
        default=1050,
        metavar="PX",
        help="mmdc -H: render viewport height in pixels (default 1050)",
    )
    args = p.parse_args(argv)
    if args.mmdc_scale <= 0:
        print("error: --mmdc-scale must be positive", file=sys.stderr)
        return 1
    if args.mmdc_width < 400 or args.mmdc_height < 400:
        print("error: --mmdc-width / --mmdc-height should be at least 400", file=sys.stderr)
        return 1

    in_path = args.input.resolve()
    if not in_path.is_file():
        print(f"error: input not found: {in_path}", file=sys.stderr)
        return 1

    out_path = args.output.resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        md = in_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        md = in_path.read_text(encoding="utf-8", errors="replace")

    math_ok = math_fail = 0
    if not getattr(args, "no_math", False):
        try:
            from math_render import render_markdown_math

            md, math_ok, math_fail = render_markdown_math(
                md,
                out_md_path=out_path,
                assets_rel=getattr(args, "math_assets_dir", "math_figures"),
            )
            if math_ok or math_fail:
                parts_m = [f"formulas: {math_ok} converted to PNG"]
                if math_fail:
                    parts_m.append(f", {math_fail} failed and kept as source")
                print("[mermaid_render] " + "".join(parts_m), file=sys.stderr)
        except ImportError:
            print(
                "[mermaid_render] matplotlib is not installed; skipping formula rendering (pip install matplotlib)",
                file=sys.stderr,
            )

    new_md, n_ok, n_fail = render_markdown_mermaid(
        md,
        out_md_path=out_path,
        assets_rel=args.assets_dir.strip("/\\") or "mermaid_figures",
        mmdc_scale=args.mmdc_scale,
        mmdc_width=args.mmdc_width,
        mmdc_height=args.mmdc_height,
    )

    out_path.write_text(new_md, encoding="utf-8")
    parts = [f"wrote {out_path} (mermaid: {n_ok} converted to PNG"]
    if n_fail:
        parts.append(f", {n_fail} failed to render and kept their fenced source")
    parts.append("）")
    print("".join(parts), file=sys.stderr)
    if n_fail:
        print(
            "[mermaid_render] continued and generated the Markdown"
            + (" and will attempt Word" if not args.no_docx else "")
            + "; check Node/mmdc or fix the syntax and re-run this script.",
            file=sys.stderr,
        )

    if args.no_docx:
        return 0

    docx_path = (
        args.docx.resolve()
        if args.docx is not None
        else out_path.with_suffix(".docx")
    )
    try_write_docx(out_path, docx_path)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
