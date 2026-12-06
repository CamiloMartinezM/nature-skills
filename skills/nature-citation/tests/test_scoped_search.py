from __future__ import annotations

import argparse
import contextlib
import csv
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit


SKILL_ROOT = Path(__file__).parents[1]
SCRIPT = SKILL_ROOT / "scripts" / "nature_citation.py"
SPEC = importlib.util.spec_from_file_location("nature_citation_scoped_search", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

CLAIM = "Garnet-type Li7La3Zr2O12 is a promising solid electrolyte for all-solid-state lithium batteries."
SENTENCE_QUERY = MODULE.query_from_segment(CLAIM)


def crossref_item(doi: str, journal: str = "Nature Materials", score: float = 1.0, title: str = "") -> dict:
    return {
        "title": [title or f"Paper {doi}"],
        "container-title": [journal],
        "DOI": doi,
        "score": score,
        "published": {"date-parts": [[2024, 1, 1]]},
        "author": [{"family": "Smith", "given": "Alfred"}],
    }


def search_args(**overrides) -> argparse.Namespace:
    values = {
        "scope": "nature",
        "rows": 30,
        "mailto": None,
        "from_year": None,
        "to_year": None,
        "max_retries": 0,
        "per_segment": 3,
        "sleep": 0,
    }
    values.update(overrides)
    return argparse.Namespace(**values)


def segment(queries: list[str] | None = None) -> object:
    return MODULE.Segment(id="S001", text=CLAIM, search_query=SENTENCE_QUERY, order=1, queries=queries or [])


class Response(io.BytesIO):
    """A urlopen result: a readable body that also works as a context manager."""

    def __enter__(self):
        return self

    def __exit__(self, *_exc):
        return False


class FakeCrossref:
    """Stand-in for fetch_crossref that answers from a table and records every request."""

    def __init__(self, by_query: dict | None = None, by_filter: dict | None = None) -> None:
        self.by_query = by_query or {}
        self.by_filter = by_filter or {}
        self.calls: list[tuple[str, tuple[str, ...]]] = []
        self.intervals: list[float] = []

    def __call__(
        self, query, rows, mailto=None, from_year=None, to_year=None, retries=2, filters=(), min_interval=0.0
    ):
        self.calls.append((query, tuple(filters)))
        self.intervals.append(min_interval)
        if self.by_filter:
            return self.by_filter.get(tuple(filters)[0], [])
        return self.by_query.get(query, [])

    @property
    def queries(self) -> list[str]:
        return [query for query, _ in self.calls]


def run_search(fake: FakeCrossref, item: object, args: argparse.Namespace) -> list[str]:
    with mock.patch.object(MODULE, "fetch_crossref", fake):
        candidates, errors = MODULE.search_segment(item, args)
    assert errors == [], errors
    return [candidate.doi for candidate in candidates]


class ScopeFilterTests(unittest.TestCase):
    def test_nature_and_science_scopes_filter_by_doi_prefix(self) -> None:
        self.assertEqual(MODULE.crossref_scope_filters("nature"), [["prefix:10.1038"]])
        self.assertEqual(MODULE.crossref_scope_filters("science"), [["prefix:10.1126"]])

    def test_cell_scope_lists_every_accepted_title_the_way_crossref_stores_it(self) -> None:
        (filters,) = MODULE.crossref_scope_filters("cell")
        self.assertEqual(len(filters), len(MODULE.CELL_EXACT | MODULE.CELL_TRENDS_EXACT))
        self.assertIn("container-title:Cell", filters)
        self.assertIn("container-title:Trends in Chemistry", filters)
        self.assertIn("container-title:Cell Host &amp; Microbe", filters)
        self.assertNotIn("container-title:Cell Host & Microbe", filters)

    def test_flagship_scope_names_the_three_flagship_titles(self) -> None:
        self.assertEqual(
            MODULE.crossref_scope_filters("flagship"),
            [["container-title:Cell", "container-title:Nature", "container-title:Science"]],
        )

    def test_cns_scope_uses_one_request_for_the_prefixes_and_one_for_cell_press(self) -> None:
        self.assertEqual(
            MODULE.crossref_scope_filters("cns"),
            [["prefix:10.1038", "prefix:10.1126"], MODULE.crossref_scope_filters("cell")[0]],
        )

    def test_scope_filters_are_sent_with_the_request(self) -> None:
        captured: dict[str, str] = {}

        def fake_urlopen(request, timeout=0):
            captured["url"] = request.full_url
            return Response(b'{"message": {"items": []}}')

        with mock.patch.object(MODULE, "urlopen", fake_urlopen):
            MODULE.fetch_crossref("garnet solid electrolyte", rows=5, filters=["prefix:10.1038"])
        sent = parse_qs(urlsplit(captured["url"]).query)
        self.assertEqual(sent["filter"], ["type:journal-article,prefix:10.1038"])
        self.assertEqual(sent["query.bibliographic"], ["garnet solid electrolyte"])


class CrossrefTextTests(unittest.TestCase):
    def test_the_ampersand_entity_in_a_journal_title_is_decoded(self) -> None:
        item = crossref_item("10.1016/j.chom.2024.01.001", journal="Cell Host &amp; Microbe")
        result = MODULE.candidate_from_crossref(item, "q")
        self.assertEqual(result.journal, "Cell Host & Microbe")
        self.assertEqual(result.family, "Cell Press")
        self.assertTrue(MODULE.in_scope(result.journal, "cell"))

    def test_escaped_comparison_signs_in_an_article_title_survive_the_export(self) -> None:
        item = crossref_item("10.1038/x", title="Leakage below &lt;1 nA and gain &gt;20 dB")
        record = MODULE.build_ris_record(MODULE.candidate_from_crossref(item, "q"))
        self.assertIn("1 nA and gain", record)
        self.assertIn("20 dB", record)


class SearchSegmentTests(unittest.TestCase):
    def test_every_request_is_confined_to_the_scope(self) -> None:
        fake = FakeCrossref(by_query={SENTENCE_QUERY: [crossref_item("10.1038/a")]})
        self.assertEqual(run_search(fake, segment(), search_args(scope="nature")), ["10.1038/a"])
        self.assertEqual(fake.calls, [(SENTENCE_QUERY, ("prefix:10.1038",))])

    def test_hits_outside_the_accepted_titles_are_still_dropped(self) -> None:
        fake = FakeCrossref(
            by_query={
                SENTENCE_QUERY: [
                    crossref_item("10.1038/bdj", journal="British Dental Journal"),
                    crossref_item("10.1038/a"),
                ]
            }
        )
        self.assertEqual(run_search(fake, segment(), search_args()), ["10.1038/a"])

    def test_hits_without_an_author_list_are_not_candidates(self) -> None:
        news = crossref_item("10.1038/d41586-022-03150-4", journal="Nature", title="A news item")
        news["author"] = []
        fake = FakeCrossref(by_query={SENTENCE_QUERY: [news, crossref_item("10.1038/a")]})
        self.assertEqual(run_search(fake, segment(), search_args()), ["10.1038/a"])

    def test_a_notice_that_updates_another_article_is_not_a_candidate(self) -> None:
        notice = crossref_item("10.1038/s41467-019-13860-5", journal="Nature Communications", title="A study of X")
        notice["update-to"] = [{"DOI": "10.1038/s41467-019-11818-1", "type": "correction", "label": "Correction"}]
        fake = FakeCrossref(by_query={SENTENCE_QUERY: [notice, crossref_item("10.1038/a")]})
        self.assertEqual(run_search(fake, segment(), search_args()), ["10.1038/a"])

    def test_a_notice_is_recognised_by_its_title_when_crossref_has_no_update_record(self) -> None:
        titles = [
            "Author Correction: Scalable machine learning approach",
            "Publisher Correction: Scalable machine learning approach",
            "Correction: Scalable machine learning approach",
            "Correction to: Scalable machine learning approach",
            "Erratum: Scalable machine learning approach",
            "Erratum for the Report 'Scalable machine learning approach' by A. Smith et al.",
            "Corrigendum: Scalable machine learning approach",
            "Addendum: Scalable machine learning approach",
            "Retraction Note: Scalable machine learning approach",
            "Retraction: Scalable machine learning approach",
            "Editorial Expression of Concern: Scalable machine learning approach",
            "Expression of Concern: Scalable machine learning approach",
            "RETRACTED ARTICLE: Scalable machine learning approach",
            "RETRACTED: Scalable machine learning approach",
            "Retraction Notice to: Scalable machine learning approach",
            "WITHDRAWN: Scalable machine learning approach",
            "Corrigendum to 'Scalable machine learning approach' [Joule 9 (2025) 101]",
            "Author Correction",
            "Erratum",
        ]
        for index, title in enumerate(titles):
            with self.subTest(title=title):
                notice = crossref_item(f"10.1038/n{index}", title=title)
                fake = FakeCrossref(by_query={SENTENCE_QUERY: [notice, crossref_item("10.1038/a")]})
                self.assertEqual(run_search(fake, segment(), search_args()), ["10.1038/a"])

    def test_research_titles_that_only_resemble_a_notice_stay_candidates(self) -> None:
        titles = [
            "Retraction of axonal branches during cortical development",
            "Correction of a pathogenic mutation by base editing",
            "Error correction in a surface-code logical qubit",
            "Erratum-free decoding of quantum low-density parity-check codes",
            "Expression of concern genes in ageing tissue",
        ]
        for index, title in enumerate(titles):
            with self.subTest(title=title):
                fake = FakeCrossref(by_query={SENTENCE_QUERY: [crossref_item(f"10.1038/r{index}", title=title)]})
                self.assertEqual(run_search(fake, segment(), search_args()), [f"10.1038/r{index}"])

    def test_a_retracted_article_is_not_a_candidate(self) -> None:
        for kind in ("retraction", "withdrawal", "removal"):
            with self.subTest(kind=kind):
                retracted = crossref_item("10.1126/science.retracted", journal="Science")
                retracted["updated-by"] = [{"DOI": "10.1126/science.notice", "type": kind}]
                fake = FakeCrossref(by_query={SENTENCE_QUERY: [retracted, crossref_item("10.1038/a")]})
                self.assertEqual(run_search(fake, segment(), search_args(scope="cns")), ["10.1038/a"])

    def test_a_corrected_article_stays_a_candidate(self) -> None:
        corrected = crossref_item("10.1038/s41467-019-11818-1", journal="Nature Communications")
        corrected["updated-by"] = [{"DOI": "10.1038/s41467-019-13860-5", "type": "correction"}]
        fake = FakeCrossref(by_query={SENTENCE_QUERY: [corrected]})
        self.assertEqual(run_search(fake, segment(), search_args()), ["10.1038/s41467-019-11818-1"])

    def test_the_search_asks_crossref_for_the_update_record(self) -> None:
        captured: dict[str, str] = {}

        def fake_urlopen(request, timeout=0):
            captured["url"] = request.full_url
            return Response(b'{"message": {"items": []}}')

        with mock.patch.object(MODULE, "urlopen", fake_urlopen):
            MODULE.fetch_crossref("garnet solid electrolyte", rows=5)
        selected = parse_qs(urlsplit(captured["url"]).query)["select"][0].split(",")
        self.assertIn("update-to", selected)
        self.assertIn("updated-by", selected)

    def test_a_notice_requested_by_doi_is_still_exported(self) -> None:
        notice = crossref_item("10.1038/s41467-019-13860-5", journal="Nature Communications", title="Author Correction: X")
        notice["update-to"] = [{"DOI": "10.1038/s41467-019-11818-1", "type": "correction"}]
        with mock.patch.object(MODULE, "fetch_crossref_doi", lambda doi, mailto=None: notice):
            candidates, errors = MODULE.fetch_doi_candidates(["10.1038/s41467-019-13860-5"], search_args())
        self.assertEqual(errors, [])
        self.assertEqual([candidate.doi for candidate in candidates], ["10.1038/s41467-019-13860-5"])

    def test_explicit_queries_are_searched_instead_of_the_sentence(self) -> None:
        fake = FakeCrossref(by_query={"LLZO lithium-ion conductor": [crossref_item("10.1038/b")]})
        item = segment(["garnet Li7La3Zr2O12 solid electrolyte", "LLZO lithium-ion conductor"])
        with mock.patch.object(MODULE, "fetch_crossref", fake):
            candidates, _ = MODULE.search_segment(item, search_args())
        self.assertEqual([candidate.doi for candidate in candidates], ["10.1038/b"])
        self.assertEqual(candidates[0].source_query, "LLZO lithium-ion conductor")
        self.assertEqual(fake.queries, ["garnet Li7La3Zr2O12 solid electrolyte", "LLZO lithium-ion conductor"])

    def test_the_sentence_is_the_fallback_when_explicit_queries_find_nothing(self) -> None:
        fake = FakeCrossref(by_query={SENTENCE_QUERY: [crossref_item("10.1038/c")]})
        self.assertEqual(run_search(fake, segment(["no such topic"]), search_args()), ["10.1038/c"])
        self.assertEqual(fake.queries[:2], ["no such topic", SENTENCE_QUERY])

    def test_hits_from_several_queries_are_interleaved_by_rank(self) -> None:
        fake = FakeCrossref(
            by_query={
                "first": [crossref_item("10.1038/a1"), crossref_item("10.1038/a2"), crossref_item("10.1038/a3")],
                "second": [crossref_item("10.1038/b1"), crossref_item("10.1038/a1")],
            }
        )
        found = run_search(fake, segment(["first", "second"]), search_args(per_segment=4))
        self.assertEqual(found, ["10.1038/a1", "10.1038/b1", "10.1038/a2", "10.1038/a3"])

    def test_cns_scope_merges_its_two_requests_by_score(self) -> None:
        fake = FakeCrossref(
            by_filter={
                "prefix:10.1038": [crossref_item("10.1038/n", score=10.0), crossref_item("10.1126/s", "Science", 5.0)],
                "container-title:Cancer Cell": [crossref_item("10.1016/j", journal="Joule", score=20.0)],
            }
        )
        found = run_search(fake, segment(), search_args(scope="cns"))
        self.assertEqual(found, ["10.1016/j", "10.1038/n", "10.1126/s"])
        self.assertEqual(len(fake.calls), 2)

    def test_every_search_request_is_given_the_interval(self) -> None:
        fake = FakeCrossref(by_query={"first": [crossref_item("10.1038/a")]})
        run_search(fake, segment(["first", "second"]), search_args(scope="cns", sleep=1.5))
        self.assertEqual(len(fake.calls), 4)
        self.assertEqual(fake.intervals, [1.5] * 4)

    def test_a_failing_request_is_tried_once_plus_the_allowed_retries(self) -> None:
        attempts: list[str] = []

        def failing_urlopen(request, timeout=0):
            attempts.append(request.full_url)
            raise OSError("HTTP Error 429: Too Many Requests")

        sentence_queries = {SENTENCE_QUERY.lower(), *(query.lower() for query in MODULE.fallback_queries_from_segment(CLAIM))}
        with mock.patch.object(MODULE, "urlopen", failing_urlopen), mock.patch.object(MODULE, "time", FakeClock()):
            with mock.patch.object(MODULE, "_last_crossref_request", None):
                candidates, errors = MODULE.search_segment(segment(["only query"]), search_args(max_retries=2))
        self.assertEqual(candidates, [])
        self.assertEqual(len(errors), 1 + len(sentence_queries))
        self.assertEqual(len(attempts), 3 * len(errors))

    def test_the_query_label_lists_the_queries_that_were_sent(self) -> None:
        self.assertEqual(segment().query_label, SENTENCE_QUERY)
        self.assertEqual(segment(["first", "second"]).query_label, "first | second")
        fake = FakeCrossref(by_query={SENTENCE_QUERY: [crossref_item("10.1038/c")]})
        item = segment(["no such topic"])
        run_search(fake, item, search_args())
        self.assertEqual(item.query_label, f"no such topic | {SENTENCE_QUERY}")
        self.assertEqual(item.as_dict()["searched_queries"], ["no such topic", SENTENCE_QUERY])


class FakeClock:
    def __init__(self) -> None:
        self.now = 100.0
        self.sleeps: list[float] = []

    def monotonic(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(round(seconds, 3))
        self.now += seconds


class PacingTests(unittest.TestCase):
    def test_consecutive_requests_are_spaced_by_the_interval(self) -> None:
        clock = FakeClock()
        with mock.patch.object(MODULE, "time", clock), mock.patch.object(MODULE, "_last_crossref_request", None):
            MODULE.wait_for_crossref(1.1)  # the first request goes out at once
            clock.now += 0.3  # that request took 0.3 s
            MODULE.wait_for_crossref(1.1)  # so the next one waits the remaining 0.8 s
            clock.now += 2.0  # a slow request
            MODULE.wait_for_crossref(1.1)  # leaves nothing to wait for
        self.assertEqual(clock.sleeps, [0.8])

    def test_every_attempt_waits_for_a_crossref_slot(self) -> None:
        attempts: list[str] = []

        def flaky_urlopen(request, timeout=0):
            attempts.append(request.full_url)
            if len(attempts) < 3:
                raise OSError("HTTP Error 429: Too Many Requests")
            return Response(b'{"message": {"items": []}}')

        with mock.patch.object(MODULE, "urlopen", flaky_urlopen), mock.patch.object(MODULE, "time", FakeClock()):
            with mock.patch.object(MODULE, "wait_for_crossref") as wait:
                MODULE.fetch_crossref("garnet", rows=5, min_interval=1.1)
        self.assertEqual(len(attempts), 3)
        self.assertEqual(wait.call_args_list, [mock.call(1.1)] * 3)

    def searched_interval(self, *options: str) -> float:
        args = MODULE.parse_args(["--claim", CLAIM, "--scope", "nature", *options])
        fake = FakeCrossref(by_query={SENTENCE_QUERY: [crossref_item("10.1038/a")]})
        run_search(fake, MODULE.build_segments(args)[0], args)
        (interval,) = fake.intervals
        return interval

    def test_searches_keep_to_one_request_per_second_by_default(self) -> None:
        self.assertGreaterEqual(self.searched_interval(), 1.0)

    def test_an_explicit_sleep_overrides_the_default_interval(self) -> None:
        self.assertEqual(self.searched_interval("--sleep", "0"), 0)
        self.assertEqual(self.searched_interval("--sleep", "2.5"), 2.5)


class QueryOptionTests(unittest.TestCase):
    def test_queries_attach_to_the_claim_before_them(self) -> None:
        args = MODULE.parse_args(
            ["--claim", "First claim sentence.", "--query", "alpha beta", "--query", "gamma delta", "--claim", CLAIM]
        )
        segments = MODULE.build_segments(args)
        self.assertEqual([item.text for item in segments], ["First claim sentence.", CLAIM])
        self.assertEqual([item.queries for item in segments], [["alpha beta", "gamma delta"], []])
        self.assertEqual(segments[0].as_dict()["queries"], ["alpha beta", "gamma delta"])

    def test_a_query_with_no_claim_before_it_is_rejected(self) -> None:
        stderr = io.StringIO()
        with self.assertRaises(SystemExit) as caught, contextlib.redirect_stderr(stderr):
            MODULE.parse_args(["--query", "alpha beta"])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("--query must come after the --claim", stderr.getvalue())

    def test_query_lines_in_a_claim_file_attach_to_the_claim_above(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "claims.txt"
            path.write_text(
                "First claim sentence.\nquery: alpha beta\nQuery:gamma delta\n\n" + CLAIM + "\n",
                encoding="utf-8",
            )
            segments = MODULE.build_segments(MODULE.parse_args(["--claim-file", str(path)]))
        self.assertEqual([item.text for item in segments], ["First claim sentence.", CLAIM])
        self.assertEqual([item.queries for item in segments], [["alpha beta", "gamma delta"], []])

    def test_a_claim_file_that_opens_with_a_query_line_is_an_error(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "claims.txt"
            path.write_text("query: alpha beta\n" + CLAIM + "\n", encoding="utf-8")
            stderr = io.StringIO()
            with contextlib.redirect_stderr(stderr), mock.patch.object(MODULE, "fetch_crossref") as fetch:
                code = MODULE.main(["--claim-file", str(path), "--outdir", directory, "--sleep", "0"])
        self.assertEqual(code, 2)
        self.assertIn("query:", stderr.getvalue())
        fetch.assert_not_called()


class ArtifactTests(unittest.TestCase):
    def test_artifacts_show_the_queries_and_take_the_export_file_stem(self) -> None:
        fake = FakeCrossref(by_query={"garnet solid electrolyte": [crossref_item("10.1038/s41467-022-35287-1")]})
        with tempfile.TemporaryDirectory() as directory:
            argv = ["--claim", CLAIM, "--query", "garnet solid electrolyte", "--scope", "nature"]
            argv += ["--outdir", directory, "--with-artifacts", "--sleep", "0"]
            with mock.patch.object(MODULE, "fetch_crossref", fake), contextlib.redirect_stdout(io.StringIO()):
                code = MODULE.main(argv)
            self.assertEqual(code, 0)
            payload = json.loads((Path(directory) / "references.json").read_text(encoding="utf-8"))
            page = (Path(directory) / "references.html").read_text(encoding="utf-8")
            with (Path(directory) / "references.tsv").open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle, delimiter="\t"))
        self.assertEqual(payload["segments"][0]["queries"], ["garnet solid electrolyte"])
        self.assertEqual(payload["segments"][0]["references"][0]["source_query"], "garnet solid electrolyte")
        self.assertIn("Query: garnet solid electrolyte", page)
        self.assertEqual([row["search_query"] for row in rows], ["garnet solid electrolyte"])

    def test_the_report_template_names_the_html_file_the_script_writes(self) -> None:
        workflow = (SKILL_ROOT / "static" / "core" / "workflow.md").read_text(encoding="utf-8")
        self.assertNotIn("citation_visualization", workflow)
        self.assertIn("references.html", workflow)


PUBMED_RECORD = """
<PubmedArticle>
  <MedlineCitation>
    <PMID>36539423</PMID>
    <Article>
      <Journal>
        <ISSN>2041-1723</ISSN>
        <JournalIssue><Volume>13</Volume><Issue>1</Issue><PubDate><Year>2022</Year></PubDate></JournalIssue>
        <Title>Nature communications</Title>
      </Journal>
      <ArticleTitle>Grain boundaries in a garnet solid electrolyte.</ArticleTitle>
      <Pagination><MedlinePgn>7822</MedlinePgn></Pagination>
      <AuthorList><Author><LastName>Smith</LastName><ForeName>Alfred</ForeName></Author></AuthorList>
    </Article>
  </MedlineCitation>
  <PubmedData><ArticleIdList><ArticleId IdType="doi">10.1038/s41467-022-35287-1</ArticleId></ArticleIdList></PubmedData>
</PubmedArticle>
"""


def run_main(argv: list[str], directory: str, **patches) -> tuple[int, str]:
    """Run the script against stand-ins for its network calls; return the exit code and stderr."""
    stderr = io.StringIO()
    with contextlib.ExitStack() as stack:
        for name, replacement in patches.items():
            stack.enter_context(mock.patch.object(MODULE, name, replacement))
        stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
        stack.enter_context(contextlib.redirect_stderr(stderr))
        code = MODULE.main([*argv, "--outdir", directory, "--sleep", "0"])
    return code, stderr.getvalue()


class CheckpointTests(unittest.TestCase):
    def test_no_checkpoint_file_is_left_beside_a_finished_export(self) -> None:
        fake = FakeCrossref(by_query={"garnet solid electrolyte": [crossref_item("10.1038/s41467-022-35287-1")]})
        for export_format, name in (("ris", "references.ris"), ("enw", "references.enw"), ("rdf", "references.rdf")):
            with self.subTest(export_format=export_format), tempfile.TemporaryDirectory() as directory:
                argv = ["--claim", CLAIM, "--query", "garnet solid electrolyte", "--scope", "nature"]
                code, _ = run_main([*argv, "--format", export_format], directory, fetch_crossref=fake)
                self.assertEqual(code, 0)
                self.assertEqual(sorted(path.name for path in Path(directory).iterdir()), [name])

    def test_the_checkpoint_is_kept_when_the_final_export_is_stopped(self) -> None:
        fake = FakeCrossref(by_query={"garnet solid electrolyte": [crossref_item("10.1038/s41467-022-35287-1")]})
        incomplete = crossref_item("10.1038/incomplete")
        incomplete["author"] = [{"family": "Smith"}]
        with tempfile.TemporaryDirectory() as directory:
            argv = ["--claim", CLAIM, "--query", "garnet solid electrolyte", "--scope", "nature"]
            code, _ = run_main(
                [*argv, "--doi", "10.1038/incomplete"],
                directory,
                fetch_crossref=fake,
                fetch_crossref_doi=lambda doi, mailto=None: incomplete,
            )
            self.assertEqual(code, 3)
            self.assertEqual(sorted(path.name for path in Path(directory).iterdir()), ["references.partial.ris"])

    def test_a_checkpoint_of_an_earlier_interrupted_run_is_cleared_too(self) -> None:
        fake = FakeCrossref(by_query={"garnet solid electrolyte": [crossref_item("10.1038/s41467-022-35287-1")]})
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "references.partial.ris").write_text("TY  - JOUR\nER  -\n", encoding="utf-8")
            argv = ["--claim", CLAIM, "--query", "garnet solid electrolyte", "--scope", "nature"]
            code, _ = run_main(argv, directory, fetch_crossref=fake)
            self.assertEqual(code, 0)
            self.assertEqual(sorted(path.name for path in Path(directory).iterdir()), ["references.ris"])

    def test_a_run_without_searches_leaves_the_checkpoint_of_another_run_alone(self) -> None:
        item = crossref_item("10.1038/s41467-022-35287-1")
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "references.partial.ris").write_text("TY  - JOUR\nER  -\n", encoding="utf-8")
            code, _ = run_main(
                ["--doi", "10.1038/s41467-022-35287-1"], directory, fetch_crossref_doi=lambda doi, mailto=None: item
            )
            self.assertEqual(code, 0)
            self.assertEqual(
                sorted(path.name for path in Path(directory).iterdir()), ["references.partial.ris", "references.ris"]
            )


class ScreeningNoteTests(unittest.TestCase):
    NOTE = "Metadata-only candidate"

    def test_a_search_hit_is_marked_as_a_metadata_only_candidate(self) -> None:
        fake = FakeCrossref(by_query={"garnet solid electrolyte": [crossref_item("10.1038/s41467-022-35287-1")]})
        with tempfile.TemporaryDirectory() as directory:
            argv = ["--claim", CLAIM, "--query", "garnet solid electrolyte", "--scope", "nature", "--with-artifacts"]
            code, _ = run_main(argv, directory, fetch_crossref=fake)
            self.assertEqual(code, 0)
            self.assertIn(self.NOTE, (Path(directory) / "references.ris").read_text(encoding="utf-8"))
            payload = json.loads((Path(directory) / "references.json").read_text(encoding="utf-8"))
        self.assertEqual(payload["references"][0]["support_grade"], "metadata-only candidate")

    def test_a_record_requested_by_doi_carries_no_screening_note(self) -> None:
        item = crossref_item("10.1038/s41467-022-35287-1")
        with tempfile.TemporaryDirectory() as directory:
            code, _ = run_main(
                ["--doi", "10.1038/s41467-022-35287-1", "--with-artifacts"],
                directory,
                fetch_crossref_doi=lambda doi, mailto=None: item,
            )
            self.assertEqual(code, 0)
            record = (Path(directory) / "references.ris").read_text(encoding="utf-8")
            payload = json.loads((Path(directory) / "references.json").read_text(encoding="utf-8"))
        self.assertIn("DO  - 10.1038/s41467-022-35287-1", record)
        self.assertNotIn(self.NOTE, record)
        self.assertEqual(payload["references"][0]["support_grade"], "not graded")
        self.assertNotIn(self.NOTE, payload["references"][0]["ris_record"])

    def test_a_record_requested_by_pmid_carries_no_screening_note(self) -> None:
        import xml.etree.ElementTree as ET

        article = ET.fromstring(PUBMED_RECORD)
        with tempfile.TemporaryDirectory() as directory:
            code, _ = run_main(["--pmid", "36539423"], directory, fetch_pubmed=lambda pmids, email=None: [article])
            self.assertEqual(code, 0)
            record = (Path(directory) / "references.ris").read_text(encoding="utf-8")
        self.assertIn("AN  - PMID:36539423", record)
        self.assertNotIn(self.NOTE, record)

    def test_a_search_hit_that_was_also_requested_by_doi_carries_no_screening_note(self) -> None:
        item = crossref_item("10.1038/s41467-022-35287-1")
        fake = FakeCrossref(by_query={"garnet solid electrolyte": [item, crossref_item("10.1038/other")]})
        with tempfile.TemporaryDirectory() as directory:
            argv = ["--claim", CLAIM, "--query", "garnet solid electrolyte", "--scope", "nature"]
            code, _ = run_main(
                [*argv, "--doi", "10.1038/s41467-022-35287-1"],
                directory,
                fetch_crossref=fake,
                fetch_crossref_doi=lambda doi, mailto=None: item,
            )
            self.assertEqual(code, 0)
            records = (Path(directory) / "references.ris").read_text(encoding="utf-8").split("ER  -")
        requested = next(record for record in records if "10.1038/s41467-022-35287-1" in record)
        other = next(record for record in records if "10.1038/other" in record)
        self.assertNotIn(self.NOTE, requested)
        self.assertIn(self.NOTE, other)

    def test_every_artifact_gives_a_requested_search_hit_the_same_grade(self) -> None:
        item = crossref_item("10.1038/s41467-022-35287-1")
        fake = FakeCrossref(by_query={"garnet solid electrolyte": [item, crossref_item("10.1038/other")]})
        with tempfile.TemporaryDirectory() as directory:
            argv = ["--claim", CLAIM, "--query", "garnet solid electrolyte", "--scope", "nature", "--with-artifacts"]
            code, _ = run_main(
                [*argv, "--doi", "10.1038/s41467-022-35287-1"],
                directory,
                fetch_crossref=fake,
                fetch_crossref_doi=lambda doi, mailto=None: item,
            )
            self.assertEqual(code, 0)
            payload = json.loads((Path(directory) / "references.json").read_text(encoding="utf-8"))
            report = (Path(directory) / "references.md").read_text(encoding="utf-8")
            page = (Path(directory) / "references.html").read_text(encoding="utf-8")
            with (Path(directory) / "references.tsv").open(encoding="utf-8", newline="") as handle:
                rows = {row["doi"]: row for row in csv.DictReader(handle, delimiter="\t")}
        grades = {record["doi"]: record["support_grade"] for record in payload["segments"][0]["references"]}
        self.assertEqual(grades, {"10.1038/s41467-022-35287-1": "not graded", "10.1038/other": "metadata-only candidate"})
        self.assertEqual(rows["10.1038/s41467-022-35287-1"]["support_grade"], "not graded")
        self.assertEqual(rows["10.1038/other"]["support_grade"], "metadata-only candidate")
        self.assertEqual(report.count("Support grade: not graded"), 1)
        self.assertEqual(report.count("Support grade: metadata-only candidate"), 1)
        self.assertEqual(page.count('<span class="grade">not graded</span>'), 1)
        self.assertEqual(page.count('<span class="grade">metadata-only</span>'), 1)

    def test_the_report_of_a_run_without_searches_claims_no_metadata_only_rows(self) -> None:
        item = crossref_item("10.1038/s41467-022-35287-1")
        with tempfile.TemporaryDirectory() as directory:
            code, _ = run_main(
                ["--doi", "10.1038/s41467-022-35287-1", "--with-artifacts"],
                directory,
                fetch_crossref_doi=lambda doi, mailto=None: item,
            )
            self.assertEqual(code, 0)
            report = (Path(directory) / "references.md").read_text(encoding="utf-8")
        self.assertNotIn("metadata-only candidate", report)
        self.assertIn("requested by DOI or PMID", report)


class PubMedRecordTests(unittest.TestCase):
    def test_a_pubmed_record_takes_the_accepted_spelling_of_its_journal(self) -> None:
        import xml.etree.ElementTree as ET

        candidate = MODULE.candidate_from_pubmed(ET.fromstring(PUBMED_RECORD))
        self.assertEqual(candidate.journal, "Nature Communications")
        self.assertEqual(candidate.family, "Nature Portfolio")

    def test_a_pubmed_title_loses_the_full_stop_pubmed_adds(self) -> None:
        import xml.etree.ElementTree as ET

        candidate = MODULE.candidate_from_pubmed(ET.fromstring(PUBMED_RECORD))
        self.assertEqual(candidate.title, "Grain boundaries in a garnet solid electrolyte")

    def test_a_pubmed_title_keeps_other_closing_punctuation(self) -> None:
        import xml.etree.ElementTree as ET

        for ending in ("Is garnet stable?", "Garnet, grain by grain...", "Stable at last!"):
            with self.subTest(ending=ending):
                xml = PUBMED_RECORD.replace("Grain boundaries in a garnet solid electrolyte.", ending)
                self.assertEqual(MODULE.candidate_from_pubmed(ET.fromstring(xml)).title, ending)


if __name__ == "__main__":
    unittest.main()
