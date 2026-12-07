import importlib.util
from pathlib import Path
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "nature_citation.py"
spec = importlib.util.spec_from_file_location("journal_scope", SCRIPT)
citation = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = citation
spec.loader.exec_module(citation)


@pytest.mark.parametrize("journal", ["Nature and Science of Sleep", "Nature Imaginary Journal", "npj Invented Journal"])
def test_brand_prefix_does_not_establish_membership(journal):
    assert citation.journal_family(journal) is None
    assert not citation.in_scope(journal, "nature")
    assert not citation.in_scope(journal, "cns")


@pytest.mark.parametrize("journal", ["Nature", "Nature Materials", "Nature Aging", "Scientific Reports", "npj Digital Medicine", "npj Computational Materials"])
def test_known_nature_titles_remain_in_scope(journal):
    assert citation.journal_family(journal) == "Nature Portfolio"
    assert citation.in_scope(journal, "nature")
    assert citation.in_scope(journal, "cns")


def test_whitespace_and_other_families_keep_their_existing_behavior():
    assert citation.in_scope("  Nature   Materials ", "nature")
    assert citation.in_scope("Science Advances", "science")
    assert citation.in_scope("Cell Reports", "cell")
    assert not citation.in_scope("Nature Materials", "flagship")
    assert citation.in_scope("Nature", "flagship")


# The eleven titles on the publisher's Communications journals page, checked 2026-12-06.
COMMUNICATIONS_TITLES = [
    "Communications AI & Computing",
    "Communications Biology",
    "Communications Chemistry",
    "Communications Earth & Environment",
    "Communications Engineering",
    "Communications Health",
    "Communications Materials",
    "Communications Medicine",
    "Communications Physics",
    "Communications Psychology",
    "Communications Sustainability",
]


@pytest.mark.parametrize("journal", COMMUNICATIONS_TITLES)
def test_communications_journals_are_nature_portfolio(journal):
    assert citation.journal_family(journal) == "Nature Portfolio"
    assert citation.in_scope(journal, "nature")
    assert citation.in_scope(journal, "cns")
    assert not citation.in_scope(journal, "flagship")


@pytest.mark.parametrize(
    "journal",
    [
        "Nature Reviews Biodiversity",
        "Nature Reviews Bioengineering",
        "Nature Reviews Clean Technology",
        "Nature Reviews Computing",
        "Nature Reviews Disease Primers",
        "Nature Reviews Electrical Engineering",
        "Nature Reviews Methods Primers",
        "Nature Reviews Urology",
        "Nature Progress Brain Health",
        "Nature Progress Oncology",
        "Nature Progress Optics & Photonics",
        "Nature Progress Sustainable Chemistry",
        "Scientific Data",
        "Scientific Reviews",
        "npj Circular Economy",
        "npj Environmental and Industrial Microbiology",
        "npj Structural Engineering",
        "npj Urology",
    ],
)
def test_the_other_series_in_the_publishers_directory_are_nature_portfolio(journal):
    assert citation.journal_family(journal) == "Nature Portfolio"
    assert citation.in_scope(journal, "nature")


@pytest.mark.parametrize(
    "journal",
    [
        "Matter",
        "iScience",
        "STAR Protocols",
        "Device",
        "Chem Catalysis",
        "Newton",
        "Cell Reports Sustainability",
        "Cell Biomaterials",
        "Cell Press Blue",
    ],
)
def test_cell_press_research_journals_are_in_scope(journal):
    assert citation.journal_family(journal) == "Cell Press"
    assert citation.in_scope(journal, "cell")
    assert citation.in_scope(journal, "cns")


@pytest.mark.parametrize(
    "journal",
    [
        "ISME Communications",
        "Humanities and Social Sciences Communications",
        "Communications Invented Journal",
        "Nature India",
        "Nature Africa",
        "Nature Digest",
        "Heliyon",
        "Leukemia",
    ],
)
def test_titles_that_only_share_a_word_or_a_publisher_stay_out(journal):
    assert citation.journal_family(journal) is None
    assert not citation.in_scope(journal, "cns")


# PubMed's own spelling of accepted journals, read from PubMed on 2026-12-06.
@pytest.mark.parametrize(
    ("spelling", "accepted"),
    [
        ("Nature communications", "Nature Communications"),
        ("Nature materials", "Nature Materials"),
        ("Nature reviews. Cancer", "Nature Reviews Cancer"),
        ("Nature reviews. Earth & environment", "Nature Reviews Earth & Environment"),
        ("Nature reviews bioengineering", "Nature Reviews Bioengineering"),
        ("Nature. Mental health", "Nature Mental Health"),
        ("Nature structural & molecular biology", "Nature Structural & Molecular Biology"),
        ("Communications biology", "Communications Biology"),
        ("Communications AI & computing", "Communications AI & Computing"),
        ("Scientific reports", "Scientific Reports"),
        ("NPJ digital medicine", "npj Digital Medicine"),
        ("Npj flexible electronics", "npj Flexible Electronics"),
        ("NPJ Parkinson's disease", "npj Parkinson's Disease"),
        ("Science (New York, N.Y.)", "Science"),
        ("Science advances", "Science Advances"),
        ("Cell host & microbe", "Cell Host & Microbe"),
        ("Cell reports. Medicine", "Cell Reports Medicine"),
        ("Cell reports. Physical science", "Cell Reports Physical Science"),
        ("Current biology : CB", "Current Biology"),
        ("Med (New York, N.Y.)", "Med"),
        ("Newton ((New York, N.Y.)", "Newton"),
        ("Newton (New York, N.Y.)", "Newton"),
        ("One earth (Cambridge, Mass.)", "One Earth"),
        ("Patterns (New York, N.Y.)", "Patterns"),
        ("Innovation (Cambridge (Mass.))", "The Innovation"),
        ("Structure (London, England : 1993)", "Structure"),
        ("Trends in genetics : TIG", "Trends in Genetics"),
        ("Trends in endocrinology and metabolism: TEM", "Trends in Endocrinology & Metabolism"),
        ("Trends in ecology & evolution", "Trends in Ecology & Evolution"),
        ("STAR protocols", "STAR Protocols"),
    ],
)
def test_pubmed_spellings_resolve_to_the_accepted_title(spelling, accepted):
    assert citation.canonical_journal(spelling) == accepted
    assert citation.journal_family(spelling) == citation.journal_family(accepted)
    assert citation.journal_family(spelling) is not None


@pytest.mark.parametrize(
    "journal",
    [
        "Science (Fictional Place)",
        "Structure (Another City)",
        "Innovation (Abingdon, England)",
        "Nature and Science of Sleep",
        "Journal of Imaginary Results",
    ],
)
def test_other_journals_keep_their_name_and_stay_unclassified(journal):
    assert citation.canonical_journal(journal) == journal
    assert citation.journal_family(journal) is None


def test_every_accepted_title_resolves_to_itself_and_to_no_other_title():
    accepted = (
        citation.NATURE_EXACT
        | citation.COMMUNICATIONS_EXACT
        | citation.NPJ_EXACT
        | citation.SCIENCE_EXACT
        | citation.CELL_EXACT
        | citation.CELL_TRENDS_EXACT
    )
    assert {citation.canonical_journal(title) for title in accepted} == accepted
    assert len({citation.journal_key(title) for title in accepted}) == len(accepted)


def test_the_npj_snapshot_is_sorted_and_free_of_duplicates():
    import json

    titles = json.loads((SCRIPT.parents[1] / "data" / "npj-journals.json").read_text(encoding="utf-8"))
    assert titles == sorted(titles, key=str.casefold)
    assert len(titles) == len(set(titles))

def test_a_title_with_other_letters_is_another_journal():
    # Letters outside ASCII are part of the name: they must not be dropped before the comparison.
    for journal in ("Nature" + chr(0xE9), "Cell " + chr(0x3B1)):
        assert citation.canonical_journal(journal) == journal
        assert citation.journal_family(journal) is None
