from __future__ import annotations

import hashlib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

# These behavior-bearing files are pinned to the reviewed migration/hardening baseline. Updating a
# hash is an explicit behavior change and must be accompanied by real conversion
# regression evidence, not only structural unit tests.
# Hashes refreshed 2026-12-07: finalize_deck_run.py and paddle_text_hints.py gained the UTF-8
# console setup of upstream commit 2bd443a, which left their hashes stale, and
# build_pptx_from_manifest.py now tags text as en-US instead of zh-CN. A fixture deck built
# before and after that change differs in the language tag alone (tests/test_text_language.py
# covers the tag).
# The same day build_pptx_from_manifest.py took Arial as the default typeface in place of
# PingFang SC and Microsoft YaHei, and its preview began to draw with Arial. Decks of ten English
# lines at 24 pt were rendered by PowerPoint on Windows before and after. Before, PowerPoint drew
# the default as Calibri and the preview showed each line 13 to 25 per cent wider than the slide.
# After, PowerPoint draws Arial and the preview is within 1.5 per cent of the slide. Text with CJK
# characters renders in both (tests/test_default_fonts.py covers the defaults and the choice of
# preview font).
BASELINE_SHA256 = {
    "prompts/page-worker-base.md": "b60403e94c76205d7bd2baa9b7886d820ce178671bcb8ad3fa99d0152ccb48c7",
    "prompts/page-worker.md": "bfca72b1544c08df2093f57631408e70c2e40439339f98ba7fa1d21c02306ca8",
    "cli/image2ppt/runtime/_page_artifacts.py": "3c86c1a9adead2046a5a8cdde52d142b8a846ba1fb6b7f6d690fc178fe5ef76a",
    "cli/image2ppt/runtime/split_alpha_components.py": "68f0fb4e9483a99694476e46c06f17d6d47f5e4c24f62be9e41a0eab33af5ce4",
    "cli/image2ppt/runtime/build_pptx_from_manifest.py": "6645213b22794a9e0079cf55a9256f6fcf533d92ad3cdf202aedf180016936e2",
    "cli/image2ppt/runtime/deck_run_state.py": "bd6bb3da7a81d9b8ee262fc606d4e77d97946d8f3de05d247cca56dba33542e6",
    "cli/image2ppt/runtime/finalize_deck_run.py": "9bc4829c23f6952eccffa548bcbefb45a395f2bba5351c2cdc92340ba1e897e4",
    # Result URL guard from PR #259; offline OCR-to-editable-PPTX evidence lives in
    # test_ocr_http.py::test_public_result_response_converts_to_editable_pptx.
    "cli/image2ppt/runtime/paddle_text_hints.py": "e4842ed93dbeb6f82dcd905e9cb2a6550be5201dc5514f834b292c3aef297603",
    "cli/image2ppt/runtime/page_job_status.py": "01e8effade4c3ab6719341c60490cb874f6c9d780e1fdbe00088696362d8703b",
    "cli/image2ppt/runtime/record_page_dispatch.py": "d91b45281c0eafa10801b1344f3c423712b5aeae0aea0231d2243003176f0522",
    "cli/image2ppt/runtime/reset_page_job.py": "81181eb9e5bb42cb973608795592d1a7c1dd04e5bd4ddd339bdc0864f080f42e",
    "cli/image2ppt/runtime/text_hints.py": "5193a1636819a96131c514b0d99b0c19ebdf5967b9665aa9299a7dbeb7cda3b5",
    "cli/image2ppt/runtime/validate_pptx.py": "284703c753facdea4c7e4f1a421043b9f93100cb80e722700813cba7759d31d5",
}


class MigrationParityTests(unittest.TestCase):
    def test_behavior_bearing_sources_match_the_migrated_baseline(self) -> None:
        mismatches = []
        for relative, expected in BASELINE_SHA256.items():
            path = ROOT / relative
            content = path.read_bytes().replace(b"\r\n", b"\n") if path.is_file() else None
            actual = hashlib.sha256(content).hexdigest() if content is not None else "missing"
            if actual != expected:
                mismatches.append(f"{relative}: expected {expected}, got {actual}")
        self.assertEqual([], mismatches)

    def test_prompt_keeps_base_then_profile_layering(self) -> None:
        base = (ROOT / "prompts/page-worker-base.md").read_text(encoding="utf-8")
        profile = (ROOT / "prompts/page-worker.md").read_text(encoding="utf-8")
        self.assertIn("Every non-text foreground visual object must be separated", base)
        self.assertIn("Do not invent an object-source strategy", base)
        self.assertIn("This addendum extends the complete local page-reconstructor prompt above", profile)
        self.assertIn("Replace only the base prompt's final page build/validate sequence", profile)


if __name__ == "__main__":
    unittest.main()
