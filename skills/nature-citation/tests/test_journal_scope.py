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
        | citation.NATURE_FORMER
        | citation.SCIENCE_FORMER
        | citation.CELL_FORMER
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


# Titles under which accepted journals appeared earlier, each with the journal it became. Read on
# 2026-12-07 from Springer Nature's KBART title list for nature.com, the NLM Catalog and Crossref.
FORMER_TITLES = [
    ("Bio/Technology", "Nature Biotechnology"),
    ("Nature Structural Biology", "Nature Structural & Molecular Biology"),
    ("Nature Clinical Practice Cardiovascular Medicine", "Nature Reviews Cardiology"),
    ("Nature Clinical Practice Endocrinology & Metabolism", "Nature Reviews Endocrinology"),
    ("Nature Clinical Practice Gastroenterology & Hepatology", "Nature Reviews Gastroenterology & Hepatology"),
    ("Nature Clinical Practice Nephrology", "Nature Reviews Nephrology"),
    ("Nature Clinical Practice Neurology", "Nature Reviews Neurology"),
    ("Nature Clinical Practice Oncology", "Nature Reviews Clinical Oncology"),
    ("Nature Clinical Practice Rheumatology", "Nature Reviews Rheumatology"),
    ("Nature Clinical Practice Urology", "Nature Reviews Urology"),
    ("Nature New Biology", "Nature"),
    ("Nature Physical Science", "Nature"),
    ("npj Aging and Mechanisms of Disease", "npj Aging"),
    ("Science's STKE", "Science Signaling"),
    ("Chemistry & Biology", "Cell Chemical Biology"),
    ("Immunology Today", "Trends in Immunology"),
    ("Molecular Medicine Today", "Trends in Molecular Medicine"),
    ("Parasitology Today", "Trends in Parasitology"),
]
FAMILY_SCOPE = {"Nature Portfolio": "nature", "Science family": "science", "Cell Press": "cell"}


@pytest.mark.parametrize(("former", "current"), FORMER_TITLES)
def test_a_paper_published_under_an_earlier_title_is_in_scope(former, current):
    family = citation.journal_family(current)
    assert family is not None
    assert citation.journal_family(former) == family
    assert citation.in_scope(former, FAMILY_SCOPE[family])
    assert citation.in_scope(former, "cns")


@pytest.mark.parametrize(("former", "current"), FORMER_TITLES)
def test_an_earlier_title_is_kept_as_the_paper_was_published(former, current):
    # A reference names the journal as it was called when the paper appeared.
    assert citation.canonical_journal(former) == former
    assert citation.canonical_journal(former.upper()) == former


def test_npj_schizophrenia_is_in_scope_for_its_npj_years_only():
    # The journal left the npj Series in 2022 as "Schizophrenia", which the directory does not list.
    assert citation.journal_family("npj Schizophrenia") == "Nature Portfolio"
    assert citation.canonical_journal("NPJ schizophrenia") == "npj Schizophrenia"
    assert citation.journal_family("Schizophrenia") is None
    assert citation.journal_family("Schizophrenia (Heidelberg, Germany)") is None


# PubMed's spelling of the earlier titles, read from PubMed on 2026-12-07.
@pytest.mark.parametrize(
    ("spelling", "accepted"),
    [
        ("Nature structural biology", "Nature Structural Biology"),
        ("Bio/technology (Nature Publishing Company)", "Bio/Technology"),
        ("Nature: New biology", "Nature New Biology"),
        ("Nature clinical practice. Cardiovascular medicine", "Nature Clinical Practice Cardiovascular Medicine"),
        ("Nature clinical practice. Endocrinology & metabolism", "Nature Clinical Practice Endocrinology & Metabolism"),
        ("Nature clinical practice. Oncology", "Nature Clinical Practice Oncology"),
        ("NPJ aging and mechanisms of disease", "npj Aging and Mechanisms of Disease"),
        ("Science's STKE : signal transduction knowledge environment", "Science's STKE"),
        ("Chemistry & biology", "Chemistry & Biology"),
        ("Immunology today", "Immunology Today"),
        ("Molecular medicine today", "Molecular Medicine Today"),
        ("Parasitology today (Personal ed.)", "Parasitology Today"),
    ],
)
def test_pubmed_spellings_of_earlier_titles_resolve_to_the_title(spelling, accepted):
    assert citation.canonical_journal(spelling) == accepted
    assert citation.journal_family(spelling) is not None


# Thirteen Crossref records of 1997 and one of 1995 carry these misspelt journal titles.
@pytest.mark.parametrize(
    ("misspelling", "accepted"),
    [("Natural Structural Biology", "Nature Structural Biology"), ("Bio/Tecnology", "Bio/Technology")],
)
def test_misspelt_crossref_titles_resolve_to_the_title(misspelling, accepted):
    assert citation.canonical_journal(misspelling) == accepted
    assert citation.journal_family(misspelling) == "Nature Portfolio"


@pytest.mark.parametrize(
    "journal",
    [
        "Folding and Design",  # a separate journal that Structure absorbed
        "Folding & design",
        "Primary Care Respiratory Journal",  # titles of npj journals from before they joined the series
        "Heritage Science",
        "Climate Action",
        "Nature Reports Climate Change",
        "Nature Precedings",
        "Science of Aging Knowledge Environment",
    ],
)
def test_related_titles_that_are_not_earlier_titles_stay_out(journal):
    assert citation.canonical_journal(journal) == journal
    assert citation.journal_family(journal) is None
    assert not citation.in_scope(journal, "cns")


def test_a_title_written_as_one_word_is_not_the_title_written_as_two():
    # "Bio/Technology" became Nature Biotechnology; "Biotechnology" is the name of other journals.
    assert citation.canonical_journal("Biotechnology") == "Biotechnology"
    assert citation.journal_family("Biotechnology") is None
    assert citation.journal_family("Biotechnology", "10.1038/nbt0783-398") is None


def test_an_apostrophe_of_either_form_or_none_spells_the_same_title():
    for spelling in ("npj Parkinson's Disease", "npj Parkinson" + chr(0x2019) + "s Disease", "NPJ Parkinsons disease"):
        assert citation.canonical_journal(spelling) == "npj Parkinson's Disease"
    assert citation.canonical_journal("Science" + chr(0x2019) + "s STKE") == "Science's STKE"


# Characters that records use in place of an apostrophe: the left and right quotation marks, the
# acute accent, the grave accent, the prime and the modifier letter apostrophe.
@pytest.mark.parametrize("mark", [chr(0x2018), chr(0x2019), chr(0xB4), chr(0x60), chr(0x2032), chr(0x2BC)])
def test_a_mark_written_for_an_apostrophe_does_not_split_a_word(mark):
    assert citation.canonical_journal("npj Parkinson" + mark + "s Disease") == "npj Parkinson's Disease"
    assert citation.canonical_journal("npj Women" + mark + "s Health") == "npj Women's Health"


def test_a_quotation_mark_around_a_word_still_separates_words():
    # Only a mark between two letters is an apostrophe.
    assert citation.journal_key("Nature 'Communications'") == citation.journal_key("Nature Communications")
    assert citation.journal_key("Cell" + chr(0x2019) + " Reports") == citation.journal_key("Cell Reports")


def test_earlier_titles_are_not_flagship_titles():
    assert not citation.in_scope("Nature New Biology", "flagship")
    assert not citation.in_scope("Science's STKE", "flagship")
    assert not citation.in_scope("Chemistry & Biology", "flagship")


def test_an_earlier_title_under_another_publishers_doi_is_not_of_the_family():
    assert citation.journal_family("Immunology Today", "10.1016/0167-5699(80)90010-9") == "Cell Press"
    assert citation.journal_family("Immunology Today", "10.1111/imt.12345") is None
