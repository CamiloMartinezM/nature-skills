#!/usr/bin/env python3
"""
Append one entry to the revision conversation log in the case directory: timestamp (local +
UTC), a summary of the user's instructions, the delivered filenames, and an excerpt of the
merge or correction summary.

The log file and its section labels are in English, matching the English disclosure it
documents.
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_LOG = "disclosure_revision_log.md"

FILE_HEADER = """# Disclosure revision log

> Appended by `iteration_dialog_log.py` or by the agent per `references/disclosure/iteration_context.md`; each entry carries its **record time** and this round's notes. Do not delete existing entries.

"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Append one revision dialog entry to case-dir log markdown"
    )
    parser.add_argument(
        "--case-dir",
        type=Path,
        required=True,
        help="case output directory (beside the disclosure .md or its parent; must already exist)",
    )
    parser.add_argument(
        "--kind",
        choices=("merge", "correct"),
        required=True,
        help="merge = merge iteration; correct = correction iteration",
    )
    parser.add_argument(
        "--user",
        default="",
        help="summary of the user's instructions this round (1-8 sentences suggested)",
    )
    parser.add_argument(
        "--summary",
        default="",
        help="short excerpt of the merge or correction summary (may match the logged section in the reply)",
    )
    parser.add_argument(
        "--artifacts",
        default="",
        help="filenames delivered this round, comma-separated, e.g. A method for XX_20260408143025.md,A method for XX_20260408143025.docx",
    )
    parser.add_argument(
        "--log-name",
        default=DEFAULT_LOG,
        help=f"log filename (default: {DEFAULT_LOG})",
    )
    args = parser.parse_args()

    case_dir = args.case_dir.expanduser().resolve()
    if not case_dir.is_dir():
        print(f"ERROR: not a directory, or does not exist: {case_dir}", file=sys.stderr)
        return 2

    log_path = case_dir / args.log_name
    now_local = datetime.now().astimezone()
    now_utc = datetime.now(timezone.utc)
    kind_label = "Merge iteration" if args.kind == "merge" else "Correction iteration"

    user_block = (args.user or "").strip() or "(--user not passed; the agent should use an editing tool to add the summary of the user's instructions to this entry.)"
    summary_block = (args.summary or "").strip() or "—"
    art = (args.artifacts or "").strip()
    if art:
        art_lines = "\n".join(f"- `{x.strip()}`" for x in art.split(",") if x.strip())
    else:
        art_lines = "—"

    entry = f"""## {now_local.strftime("%Y-%m-%d %H:%M:%S")} (local) · {now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")} (UTC)

**Type**: {kind_label}

**Summary of the user's instructions**:

{user_block}

**Files delivered this round**:

{art_lines}

**Merge/correction summary excerpt**:

{summary_block}

---

"""

    if log_path.exists():
        prev = log_path.read_text(encoding="utf-8")
        if prev and not prev.endswith("\n"):
            prev += "\n"
        log_path.write_text(prev + "\n" + entry, encoding="utf-8")
    else:
        log_path.write_text(FILE_HEADER + "\n" + entry, encoding="utf-8")

    print(f"LOG_FILE={log_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
