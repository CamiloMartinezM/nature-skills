#!/usr/bin/env python3
"""
Segment manuscript text, search strict Nature/CNS-family citation candidates, and export a
reference-manager file. By default the script writes one inspectable `.ris` file.

Optional review artifacts can still be generated, but they are opt-in.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Sequence
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
try:
    import defusedxml.ElementTree as ET
except ImportError as error:
    # The one package outside the standard library; it reads PubMed's XML safely.
    _requirements = Path(__file__).resolve().parents[1] / "requirements.txt"
    _missing = (
        "nature_citation.py needs the package defusedxml, which is not installed for this Python. "
        f'Install it with: "{sys.executable}" -m pip install -r "{_requirements}"'
    )
    if __name__ == "__main__":
        sys.exit(_missing)
    raise ModuleNotFoundError(_missing) from error
xml_escape = lambda data: data.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
quoteattr = lambda data: '"%s"' % xml_escape(data).replace('"', "&quot;")


CROSSREF_API = "https://api.crossref.org/works"
PUBMED_EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
# The requests name a contact address only when the user gives one (--mailto, --ncbi-email).
USER_AGENT = "codex-nature-citation/1.0"
EXPORT_FORMAT_CHOICES = ("enw", "ris", "zotero-rdf", "rdf")
DEFAULT_EXPORT_FORMAT = "ris"
ZOTERO_RDF_NS = {
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "z": "http://www.zotero.org/namespaces/export#",
    "dcterms": "http://purl.org/dc/terms/",
    "bib": "http://purl.org/net/biblio#",
    "foaf": "http://xmlns.com/foaf/0.1/",
    "dc": "http://purl.org/dc/elements/1.1/",
    "prism": "http://prismstandard.org/namespaces/1.2/basic/",
}


# Nature Portfolio titles, by the series of the publisher's "About our journals" pages
# (https://www.nature.com/nature-portfolio/about-journals), checked 2026-12-06: Nature, the Nature
# research journals, the Nature Reviews journals with Nature Protocols, Nature Communications, the
# Nature Progress journals and the Scientific series. The Communications journals and the npj
# Series have their own lists below.
NATURE_EXACT = {
    "Nature",
    # Research titles verified against the publisher's research-journals directory.
    "Nature Aging",
    "Nature Astronomy",
    "Nature Biomedical Engineering",
    "Nature Catalysis",
    "Nature Chemical Engineering",
    "Nature Cities",
    "Nature Health",
    "Nature Mechanical Engineering",
    "Nature Mental Health",
    "Nature Sensors",
    "Nature Sustainability",
    "Nature Synthesis",
    "Nature Water",
    "Nature Biotechnology",
    "Nature Cancer",
    "Nature Cardiovascular Research",
    "Nature Cell Biology",
    "Nature Chemical Biology",
    "Nature Chemistry",
    "Nature Climate Change",
    "Nature Communications",
    "Nature Computational Science",
    "Nature Ecology & Evolution",
    "Nature Electronics",
    "Nature Energy",
    "Nature Food",
    "Nature Genetics",
    "Nature Geoscience",
    "Nature Human Behaviour",
    "Nature Immunology",
    "Nature Machine Intelligence",
    "Nature Materials",
    "Nature Medicine",
    "Nature Metabolism",
    "Nature Methods",
    "Nature Microbiology",
    "Nature Nanotechnology",
    "Nature Neuroscience",
    "Nature Photonics",
    "Nature Physics",
    "Nature Plants",
    "Nature Progress Brain Health",
    "Nature Progress Oncology",
    "Nature Progress Optics & Photonics",
    "Nature Progress Sustainable Chemistry",
    "Nature Protocols",
    "Nature Reviews Biodiversity",
    "Nature Reviews Bioengineering",
    "Nature Reviews Cancer",
    "Nature Reviews Cardiology",
    "Nature Reviews Chemistry",
    "Nature Reviews Clean Technology",
    "Nature Reviews Clinical Oncology",
    "Nature Reviews Computing",
    "Nature Reviews Disease Primers",
    "Nature Reviews Drug Discovery",
    "Nature Reviews Earth & Environment",
    "Nature Reviews Electrical Engineering",
    "Nature Reviews Endocrinology",
    "Nature Reviews Gastroenterology & Hepatology",
    "Nature Reviews Genetics",
    "Nature Reviews Immunology",
    "Nature Reviews Materials",
    "Nature Reviews Methods Primers",
    "Nature Reviews Microbiology",
    "Nature Reviews Molecular Cell Biology",
    "Nature Reviews Nephrology",
    "Nature Reviews Neurology",
    "Nature Reviews Neuroscience",
    "Nature Reviews Physics",
    "Nature Reviews Psychology",
    "Nature Reviews Rheumatology",
    "Nature Reviews Urology",
    "Nature Structural & Molecular Biology",
    "Scientific Data",
    "Scientific Reports",
    "Scientific Reviews",
}


# The publisher's Communications journals directory, checked 2026-12-06.
# https://www.nature.com/nature-portfolio/about-journals/communications-journals
# A title that merely contains the word (ISME Communications, Humanities and Social Sciences
# Communications) belongs to another publisher programme and stays out.
COMMUNICATIONS_EXACT = {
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
}


# Explicit names from the publisher's npj Series directory, checked 2026-12-06.
# https://www.nature.com/nature-portfolio/about-journals/npj-series
NPJ_EXACT = set(json.loads((Path(__file__).resolve().parents[1] / "data" / "npj-journals.json").read_text(encoding="utf-8")))


SCIENCE_EXACT = {
    "Science",
    "Science Advances",
    "Science Immunology",
    "Science Robotics",
    "Science Signaling",
    "Science Translational Medicine",
}


# Cell Press research journals, each checked against its Crossref records on 2026-12-06. Partner
# and society journals stay out, except The Innovation; so does the broad-scope Heliyon.
CELL_EXACT = {
    "Cell",
    "Cancer Cell",
    "Cell Biomaterials",
    "Cell Chemical Biology",
    "Cell Genomics",
    "Cell Host & Microbe",
    "Cell Metabolism",
    "Cell Press Blue",
    "Cell Reports",
    "Cell Reports Medicine",
    "Cell Reports Methods",
    "Cell Reports Physical Science",
    "Cell Reports Sustainability",
    "Cell Stem Cell",
    "Cell Systems",
    "Chem",
    "Chem Catalysis",
    "Current Biology",
    "Developmental Cell",
    "Device",
    "Immunity",
    "iScience",
    "Joule",
    "Matter",
    "Med",
    "Molecular Cell",
    "Neuron",
    "Newton",
    "One Earth",
    "Patterns",
    "STAR Protocols",
    "Structure",
    "The Innovation",
}


CELL_TRENDS_EXACT = {
    "Trends in Biochemical Sciences",
    "Trends in Biotechnology",
    "Trends in Cancer",
    "Trends in Cell Biology",
    "Trends in Chemistry",
    "Trends in Cognitive Sciences",
    "Trends in Ecology & Evolution",
    "Trends in Endocrinology & Metabolism",
    "Trends in Genetics",
    "Trends in Immunology",
    "Trends in Microbiology",
    "Trends in Molecular Medicine",
    "Trends in Neurosciences",
    "Trends in Parasitology",
    "Trends in Pharmacological Sciences",
    "Trends in Plant Science",
}


FLAGSHIP = {"Nature", "Science", "Cell"}


# Titles under which journals of the lists above appeared earlier, with their papers registered
# under the family's DOI prefix. A paper keeps the title it was published under, so these are
# accepted beside the current titles and never rewritten to them.
# Read on 2026-12-07 from the predecessor links of Springer Nature's KBART title list for
# nature.com (https://metadata.springernature.com/metadata/kbart) and the "Preceding" titles of
# the NLM Catalog; every title occurs in Crossref records under the publisher's DOI prefix.
NATURE_FORMER = {
    "Bio/Technology",  # 1983-1996, now Nature Biotechnology
    "Nature Clinical Practice Cardiovascular Medicine",  # 2004-2009, now Nature Reviews Cardiology
    "Nature Clinical Practice Endocrinology & Metabolism",  # 2005-2009, now Nature Reviews Endocrinology
    "Nature Clinical Practice Gastroenterology & Hepatology",  # 2004-2009, now the Nature Reviews title
    "Nature Clinical Practice Nephrology",  # 2005-2009, now Nature Reviews Nephrology
    "Nature Clinical Practice Neurology",  # 2005-2009, now Nature Reviews Neurology
    "Nature Clinical Practice Oncology",  # 2004-2009, now Nature Reviews Clinical Oncology
    "Nature Clinical Practice Rheumatology",  # 2005-2009, now Nature Reviews Rheumatology
    "Nature Clinical Practice Urology",  # 2004-2009, now Nature Reviews Urology
    # From 1971 to 1973 Nature was issued in three parts; these are the other two, which Nature
    # absorbed again.
    "Nature New Biology",
    "Nature Physical Science",
    "Nature Structural Biology",  # 1994-2003, now Nature Structural & Molecular Biology
    "npj Aging and Mechanisms of Disease",  # 2015-2021, now npj Aging
    # An npj journal from 2015 to 2021. It continues as "Schizophrenia", which the npj Series
    # directory does not list, so only the npj years are in scope.
    "npj Schizophrenia",
}
SCIENCE_FORMER = {
    "Science's STKE",  # 1999-2007, now Science Signaling
}
CELL_FORMER = {
    "Chemistry & Biology",  # 1994-2015, now Cell Chemical Biology
    "Immunology Today",  # 1980-2000, now Trends in Immunology
    "Molecular Medicine Today",  # 1995-2000, now Trends in Molecular Medicine
    "Parasitology Today",  # 1985-2000, now Trends in Parasitology
}
FORMER_TITLES = NATURE_FORMER | SCIENCE_FORMER | CELL_FORMER

ACCEPTED_TITLES = (
    NATURE_EXACT | COMMUNICATIONS_EXACT | NPJ_EXACT | SCIENCE_EXACT | CELL_EXACT | CELL_TRENDS_EXACT | FORMER_TITLES
)

# PubMed writes these accepted journals with a place, an abbreviation or another addition; the
# keys are its spellings, read from PubMed on 2026-12-06 and 2026-12-07. The place tells
# same-named journals apart, so only the full spelling is an alias: "Structure (London, England :
# 1993)" is Structure, another "Structure (...)" is not.
PUBMED_TITLE_ALIASES = {
    "Bio/technology (Nature Publishing Company)": "Bio/Technology",
    "Current biology : CB": "Current Biology",
    "Innovation (Cambridge (Mass.))": "The Innovation",
    "Med (New York, N.Y.)": "Med",
    "Newton (New York, N.Y.)": "Newton",
    "One earth (Cambridge, Mass.)": "One Earth",
    "Parasitology today (Personal ed.)": "Parasitology Today",
    "Patterns (New York, N.Y.)": "Patterns",
    "Science (New York, N.Y.)": "Science",
    "Science's STKE : signal transduction knowledge environment": "Science's STKE",
    "Structure (London, England : 1993)": "Structure",
    "Trends in endocrinology and metabolism: TEM": "Trends in Endocrinology & Metabolism",
    "Trends in genetics : TIG": "Trends in Genetics",
}

# Journal titles that some Crossref records misspell: thirteen records of 1997 and one of 1995.
CROSSREF_TITLE_MISSPELLINGS = {
    "Bio/Tecnology": "Bio/Technology",
    "Natural Structural Biology": "Nature Structural Biology",
}


# An apostrophe between two letters, in the forms records write it: the plain one, the left and
# right quotation marks, the acute and grave accents, the prime and the modifier letter.
APOSTROPHE_IN_A_WORD = re.compile(
    r"(?<=[^\W\d_])"
    r"['`\N{LEFT SINGLE QUOTATION MARK}\N{RIGHT SINGLE QUOTATION MARK}\N{ACUTE ACCENT}\N{PRIME}"
    r"\N{MODIFIER LETTER APOSTROPHE}]"
    r"(?=[^\W\d_])"
)


def journal_key(title: str) -> str:
    """Reduce a journal title to its words: letters and digits of whatever script, in lower case.

    Crossref writes "Nature Reviews Cancer" and PubMed "Nature reviews. Cancer"; "&" and "and"
    alternate too. Titles that differ only in case, punctuation or the space between words share
    a key. The words themselves stay apart, so "Biotechnology" is not "Bio/Technology"; an
    apostrophe inside a word, in whatever form or left out, does not split it.
    """
    spelled = APOSTROPHE_IN_A_WORD.sub("", (title or "").casefold().replace("&", " and "))
    return " ".join(re.findall(r"[^\W_]+", spelled))


CANONICAL_TITLES = {journal_key(title): title for title in ACCEPTED_TITLES}
CANONICAL_TITLES.update({journal_key(alias): title for alias, title in PUBMED_TITLE_ALIASES.items()})
CANONICAL_TITLES.update({journal_key(alias): title for alias, title in CROSSREF_TITLE_MISSPELLINGS.items()})


@dataclass
class Segment:
    id: str
    text: str
    search_query: str
    order: int
    queries: list[str] = field(default_factory=list)
    searched: list[str] = field(default_factory=list)

    @property
    def query_label(self) -> str:
        """The search terms to show for the segment: the queries sent for it, once it was searched."""
        return " | ".join(self.searched or self.queries) or self.search_query

    def as_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "order": self.order,
            "text": self.text,
            "search_query": self.search_query,
            "queries": list(self.queries),
            "searched_queries": list(self.searched),
        }


@dataclass
class Candidate:
    title: str
    journal: str
    family: str
    year: str
    y1: str
    doi: str
    url: str
    volume: str
    issue: str
    start_page: str
    end_page: str
    issn: str
    authors: list[str]
    abstract: str
    type: str
    score: float
    source_query: str
    pmid: str = ""
    source_catalog: str = "Crossref"
    author_warnings: list[str] = field(default_factory=list)
    # True for a record the caller asked for with --doi or --pmid; a search hit stays False.
    requested: bool = False
    # Corrections, retractions and the like that the source lists for this paper:
    # [{"type": "retraction", "doi": "10.xxxx/notice"}]. The DOI is empty when the source gives none.
    update_notices: list[dict[str, str]] = field(default_factory=list)

    @property
    def doi_url(self) -> str:
        return f"https://doi.org/{self.doi}" if self.doi else self.url

    @property
    def key(self) -> str:
        if self.doi:
            return self.doi.lower()
        return f"{self.title.lower()}|{self.journal.lower()}"

    @property
    def first_author(self) -> str:
        if not self.authors:
            return "Unknown author"
        return self.authors[0].split(",", 1)[0]

    @property
    def citation_marker(self) -> str:
        if self.year:
            return f"({self.first_author} et al., {self.year})"
        return f"({self.first_author} et al.)"

    @property
    def page_range(self) -> str:
        if self.start_page and self.end_page:
            return f"{self.start_page}-{self.end_page}"
        return self.start_page

    @property
    def identifier_url(self) -> str:
        return self.doi_url or self.url

    @property
    def article_resource(self) -> str:
        if self.identifier_url:
            return self.identifier_url
        return f"urn:candidate:{stable_hash(self.key or self.title or 'candidate')}"

    @property
    def journal_resource(self) -> str:
        return build_journal_resource(self)

    @property
    def zotero_citation_key(self) -> str:
        return build_zotero_citation_key(self)

    def notice_lines(self, serious_only: bool = False) -> list[str]:
        """One line per post-publication notice, for notes and reports."""
        lines = []
        for notice in self.update_notices:
            if serious_only and notice["type"] not in SERIOUS_UPDATES:
                continue
            line = f"Post-publication notice: {notice['type'].replace('_', ' ')}"
            lines.append(f"{line}, https://doi.org/{notice['doi']}" if notice["doi"] else line)
        return lines

    @property
    def support_grade(self) -> str:
        """What the script can say about support: nothing beyond the metadata it retrieved."""
        return "not graded" if self.requested else "metadata-only candidate"

    @property
    def screening_note(self) -> str:
        if self.requested:
            return "Requested by DOI or PMID; the script did not assess what it supports."
        return "Inspect abstract/publisher page before citing this paper as support."

    def as_dict(self) -> dict[str, Any]:
        return {
            "title": self.title,
            "journal": self.journal,
            "family": self.family,
            "year": self.year,
            "doi": self.doi,
            "pmid": self.pmid,
            "url": self.url,
            "doi_url": self.doi_url,
            "volume": self.volume,
            "issue": self.issue,
            "start_page": self.start_page,
            "end_page": self.end_page,
            "issn": self.issn,
            "authors": self.authors,
            "abstract": self.abstract,
            "type": self.type,
            "score": self.score,
            "source_query": self.source_query,
            "source_catalog": self.source_catalog,
            "author_metadata_status": "complete" if not self.author_warnings else "incomplete",
            "author_warnings": self.author_warnings,
            "citation_marker": self.citation_marker,
            "support_grade": self.support_grade,
            "screening_note": self.screening_note,
            "update_notices": [dict(notice) for notice in self.update_notices],
            "enw_record": build_enw_record(self),
            "ris_record": build_ris_record(self),
            "journal_resource": self.journal_resource,
            "zotero_rdf_article": build_zotero_rdf_article(self),
            "zotero_rdf_journal": build_zotero_rdf_journal(self),
        }


def normalize_title(title: str) -> str:
    return re.sub(r"\s+", " ", title or "").strip()


def stable_hash(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:12]


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", (value or "").lower()).strip("-")
    return slug or "item"


def normalize_export_format(value: str | None) -> str:
    if not value:
        return DEFAULT_EXPORT_FORMAT
    if value == "rdf":
        return "zotero-rdf"
    return value


def infer_export_format(output_path: Path | None) -> str:
    if output_path is None:
        return DEFAULT_EXPORT_FORMAT
    suffix = output_path.suffix.lower()
    if suffix == ".ris":
        return "ris"
    if suffix == ".rdf":
        return "zotero-rdf"
    if suffix == ".enw":
        return "enw"
    return DEFAULT_EXPORT_FORMAT


def export_filename(export_format: str, base: str = "references") -> str:
    if export_format == "ris":
        return f"{base}.ris"
    if export_format == "zotero-rdf":
        return f"{base}.rdf"
    return f"{base}.enw"


def slug_from_text(text: str, max_words: int = 6) -> str:
    """Derive a filename slug from the first meaningful words of manuscript text."""
    text = clean_text(text)
    text = re.sub(r"\[[^\]]+\]|\([A-Za-z]+ et al\.,? \d{4}\)", " ", text)
    # Words are ASCII alphanumeric runs or runs of CJK Unified Ideographs (U+4E00-U+9FFF).
    words = re.findall(r"[A-Za-z0-9]+|[\u4e00-\u9fff]+", text)
    stopwords = {
        "the", "a", "an", "and", "or", "of", "to", "in", "for", "by", "with", "on", "at",
        "from", "is", "are", "was", "were", "be", "been", "being", "that", "this", "these",
        "those", "it", "its", "can", "may", "could", "not", "but", "as", "if", "into",
    }
    content = [w for w in words if w.lower() not in stopwords]
    slug = "-".join(w.lower() for w in content[:max_words])
    return slug or "references"


def export_label(export_format: str) -> str:
    if export_format == "ris":
        return "RIS"
    if export_format == "zotero-rdf":
        return "Zotero RDF"
    return "ENW"


def make_partial_path(path: Path) -> Path:
    return path.with_name(f"{path.stem}.partial{path.suffix}")


def retry_with_backoff(action: Callable[[], Any], max_retries: int, base_delay: float = 0.5) -> Any:
    last_error: Exception | None = None
    retries = max(0, max_retries)
    for attempt in range(retries + 1):
        try:
            return action()
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            if attempt >= retries:
                break
            time.sleep(base_delay * (2 ** attempt))
    if last_error is not None:
        raise last_error
    raise RuntimeError("retry_with_backoff() exited without returning or raising")


def resolve_batch_size(segment_count: int, args: argparse.Namespace) -> int:
    if getattr(args, "batch_size", 0) and args.batch_size > 0:
        return max(1, args.batch_size)
    if segment_count > 10:
        return 10
    return 0


def chunk_segments(segments: list[Segment], batch_size: int) -> list[list[Segment]]:
    if not segments:
        return []
    if batch_size <= 0 or batch_size >= len(segments):
        return [segments]
    return [segments[idx : idx + batch_size] for idx in range(0, len(segments), batch_size)]


def limit_segments(segments: list[Segment], max_segments: int) -> tuple[list[Segment], int]:
    if max_segments and max_segments > 0 and len(segments) > max_segments:
        return segments[:max_segments], len(segments) - max_segments
    return segments, 0


def zotero_date_value(item: Candidate) -> str:
    if item.y1:
        return item.y1.replace("/", "-")
    return item.year


def split_author_parts(name: str) -> tuple[str, str]:
    if name.endswith(","):
        return name[:-1].replace(",,", ",").strip(), ""
    if "," in name:
        family, given = name.split(",", 1)
        return family.strip(), given.strip()
    parts = [part for part in name.split() if part]
    if not parts:
        return "", ""
    if len(parts) == 1:
        return parts[0], ""
    return parts[-1], " ".join(parts[:-1])


def build_journal_resource(item: Candidate) -> str:
    parts: list[str] = []
    if item.issn:
        parts.append(f"issn:{slugify(item.issn)}")
    elif item.journal:
        parts.append(f"title:{slugify(item.journal)}")
    else:
        parts.append(f"record:{stable_hash(item.key or item.title or 'journal')}")
    if item.volume:
        parts.append(f"vol:{slugify(item.volume)}")
    if item.issue:
        parts.append(f"issue:{slugify(item.issue)}")
    return "urn:" + ":".join(parts)


def build_zotero_citation_key(item: Candidate) -> str:
    first_author = slugify(item.first_author)
    title_words = re.findall(r"[A-Za-z0-9]+", item.title)[:3]
    title_part = "".join(word.capitalize() for word in title_words) or "Item"
    year = item.year or "n.d."
    return f"{first_author}{title_part}{year}"


def canonical_journal(journal: str) -> str:
    """Return the accepted spelling of a journal title, or the title as given when it is not accepted."""
    cleaned = normalize_title(journal)
    return CANONICAL_TITLES.get(journal_key(cleaned), cleaned)


# DOI prefixes of the three publishers. Cell Press has none of its own; it publishes under
# Elsevier's.
NATURE_DOI_PREFIX = "10.1038"
SCIENCE_DOI_PREFIX = "10.1126"
CELL_DOI_PREFIX = "10.1016"
FAMILY_DOI_PREFIX = {
    "Nature Portfolio": NATURE_DOI_PREFIX,
    "Science family": SCIENCE_DOI_PREFIX,
    "Cell Press": CELL_DOI_PREFIX,
}


def journal_family(journal: str, doi: str = "") -> str | None:
    """Return the publisher family of an accepted title, current or earlier.

    A title alone does not identify a journal: other publishers run a "Device" and a "Structure".
    When the DOI is known and belongs to another publisher, the record is not of the family.
    """
    journal = canonical_journal(journal)
    if not journal:
        return None
    if journal in NATURE_EXACT or journal in COMMUNICATIONS_EXACT or journal in NPJ_EXACT or journal in NATURE_FORMER:
        family = "Nature Portfolio"
    elif journal in SCIENCE_EXACT or journal in SCIENCE_FORMER:
        family = "Science family"
    elif journal in CELL_EXACT or journal in CELL_TRENDS_EXACT or journal in CELL_FORMER:
        family = "Cell Press"
    else:
        return None
    if doi and not doi.strip().lower().startswith(FAMILY_DOI_PREFIX[family] + "/"):
        return None
    return family


def in_scope(journal: str, scope: str, doi: str = "") -> bool:
    journal = canonical_journal(journal)
    if not journal:
        return False
    family = journal_family(journal, doi)
    if scope == "flagship":
        return journal in FLAGSHIP and family is not None
    if scope == "nature":
        return family == "Nature Portfolio"
    if scope == "science":
        return family == "Science family"
    if scope == "cell":
        return family == "Cell Press"
    return family in {"Nature Portfolio", "Science family", "Cell Press"}


def crossref_scope_filters(scope: str) -> list[list[str]]:
    """Return the Crossref filters that confine a search to the scope, one request per list.

    Without them a search ranks the articles of every publisher together, and the journals in
    scope seldom reach the first rows. Crossref joins filters of one name with OR and filters of
    different names with AND. A DOI prefix confines a search to the publisher; in_scope() still
    decides which of its journals are accepted. Cell Press shares Elsevier's prefix with thousands
    of journals, so it is filtered by exact title as well, with "&" written as "&amp;" because
    that is how Crossref stores journal titles. The prefix stays in that request: it keeps out
    the journals of other publishers that carry the same title.
    """
    nature = [f"prefix:{NATURE_DOI_PREFIX}"]
    science = [f"prefix:{SCIENCE_DOI_PREFIX}"]
    cell = [
        f"container-title:{html.escape(title, quote=False)}"
        for title in sorted(CELL_EXACT | CELL_TRENDS_EXACT | CELL_FORMER)
    ]
    cell.append(f"prefix:{CELL_DOI_PREFIX}")
    if scope == "nature":
        return [nature]
    if scope == "science":
        return [science]
    if scope == "cell":
        return [cell]
    if scope == "flagship":
        titles = [f"container-title:{title}" for title in sorted(FLAGSHIP)]
        prefixes = [f"prefix:{prefix}" for prefix in sorted(FAMILY_DOI_PREFIX.values())]
        return [titles + prefixes]
    return [nature + science, cell]


def first(values: list[Any] | None, default: str = "") -> str:
    if not values:
        return default
    value = values[0]
    if isinstance(value, str):
        return value
    return default


def date_parts(item: dict[str, Any]) -> list[int]:
    for key in ("published-print", "published-online", "published", "issued"):
        parts = (item.get(key) or {}).get("date-parts")
        if not (parts and parts[0]):
            continue
        # Crossref uses [[null]] for an unknown date; keep only the leading integer fields.
        clean: list[int] = []
        for value in parts[0]:
            if not isinstance(value, int) or isinstance(value, bool):
                break
            clean.append(value)
        if clean:
            return clean
    return []


def year_from_item(item: dict[str, Any]) -> str:
    parts = date_parts(item)
    return str(parts[0]) if parts else ""


def y1_from_item(item: dict[str, Any]) -> str:
    parts = date_parts(item)
    if not parts:
        return ""
    year = f"{parts[0]:04d}"
    month = f"{parts[1]:02d}" if len(parts) > 1 else "01"
    day = f"{parts[2]:02d}" if len(parts) > 2 else "01"
    return f"{year}/{month}/{day}"


def endnote_corporate_author(name: str) -> str:
    """Return an EndNote-safe corporate author name.

    EndNote requires a trailing comma to prevent a corporate name from being
    inverted. Embedded commas are doubled so they remain part of the name.
    """
    normalized = clean_text(name).rstrip(",").strip()
    if not normalized:
        return ""
    return f"{normalized.replace(',', ',,')},"


def author_name(author: dict[str, Any]) -> str:
    family = clean_text(str(author.get("family") or ""))
    given = clean_text(str(author.get("given") or ""))
    suffix = clean_text(str(author.get("suffix") or ""))
    literal = clean_text(str(author.get("name") or ""))
    if literal and not family and not given:
        return endnote_corporate_author(literal)
    if family and given:
        parts = [family, given]
        if suffix:
            parts.append(suffix)
        return ", ".join(parts)
    return family or given or literal


def crossref_author_warnings(raw_authors: list[dict[str, Any]], authors: list[str]) -> list[str]:
    warnings: list[str] = []
    if not raw_authors or not authors:
        return ["No structured author list was supplied by the metadata source."]
    for index, author in enumerate(raw_authors, 1):
        family = clean_text(str(author.get("family") or ""))
        given = clean_text(str(author.get("given") or ""))
        literal = clean_text(str(author.get("name") or ""))
        if literal and not family and not given:
            continue
        if not family or not given:
            warnings.append(
                f"Author {index} lacks a {'family name' if not family else 'given name or initials'} in structured metadata."
            )
    return warnings


def pages(item: dict[str, Any]) -> tuple[str, str]:
    page = item.get("page", "") or item.get("article-number", "")
    if not page:
        return "", ""
    if "-" in page:
        start, end = page.split("-", 1)
        return start.strip(), end.strip()
    return page.strip(), ""


def clean_text(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def ris_escape(text: str) -> str:
    return clean_text(text).replace("\n", " ").replace("\r", " ")


def split_sentences(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text.strip())
    if not text:
        return []
    # Split after ASCII or CJK sentence-final punctuation (ideographic full stop, full-width "!" and
    # "?"); CJK punctuation also ends a sentence without a following space.
    pattern = r"(?<=[.!?\u3002\uff01\uff1f])\s+|(?<=[\u3002\uff01\uff1f])"
    return [part.strip() for part in re.split(pattern, text) if part.strip()]


def looks_like_heading(text: str) -> bool:
    stripped = text.strip()
    if len(stripped) > 90:
        return False
    # ASCII and CJK (ideographic full stop, full-width "!" and "?") sentence-final punctuation.
    if stripped.endswith((".", "\u3002", "!", "\uff01", "?", "\uff1f")):
        return False
    words = stripped.split()
    # ASCII and full-width commas and semicolons.
    if 0 < len(words) <= 8 and not any(char in stripped for char in ",;\uff0c\uff1b"):
        return True
    return False


def query_from_segment(text: str, max_words: int = 26) -> str:
    text = clean_text(text)
    text = re.sub(r"\[[^\]]+\]|\([A-Za-z]+ et al\.,? \d{4}\)", " ", text)
    words = re.findall(r"[A-Za-z0-9α-ωΑ-Ωβγδκλμνπρστυφχψω\-]+|[\u4e00-\u9fff]+", text)
    if not words:
        return text[:240]
    return " ".join(words[:max_words])


def fallback_queries_from_segment(text: str) -> list[str]:
    words = re.findall(r"[A-Za-z0-9α-ωΑ-Ωβγδκλμνπρστυφχψω\-]+|[\u4e00-\u9fff]+", clean_text(text))
    if not words:
        return []
    stopwords = {
        "the", "a", "an", "and", "or", "of", "to", "in", "for", "by", "with", "on", "at", "from",
        "reveals", "reveal", "revealed", "promote", "promotes", "promoted", "promoting",
        "suppress", "suppresses", "suppressing", "show", "shows", "showed", "indicate", "indicates",
        "indicated", "identify", "identifies", "identified", "can", "may", "could", "is", "are",
        "was", "were", "be", "been", "being", "that", "this", "these", "those",
    }
    content = [word for word in words if word.lower() not in stopwords]
    candidates: list[str] = []
    if len(content) >= 3:
        candidates.append(" ".join(content[:12]))
    if len(content) >= 5:
        candidates.append(" ".join(content[:8]))
    deduped: list[str] = []
    seen: set[str] = set()
    for candidate in candidates:
        normalized = candidate.lower().strip()
        if normalized and normalized not in seen:
            seen.add(normalized)
            deduped.append(candidate)
    return deduped


def segment_text(text: str, max_chars: int = 700) -> list[Segment]:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not normalized:
        return []
    paragraphs = [part.strip() for part in re.split(r"\n\s*\n+", normalized) if part.strip()]
    raw_segments: list[str] = []
    for paragraph in paragraphs:
        if looks_like_heading(paragraph):
            continue
        sentences = split_sentences(paragraph)
        if len(sentences) > 1:
            raw_segments.extend(sentences)
        elif len(paragraph) <= max_chars:
            raw_segments.append(re.sub(r"\s+", " ", paragraph))
        else:
            raw_segments.extend(sentences)
    segments: list[Segment] = []
    for idx, segment in enumerate(raw_segments, 1):
        cleaned = clean_text(segment)
        if len(cleaned) < 10:
            continue
        segments.append(
            Segment(
                id=f"S{len(segments) + 1:03d}",
                text=cleaned,
                search_query=query_from_segment(cleaned),
                order=len(segments) + 1,
            )
        )
    return segments


# Titles of correction, erratum and retraction notices, and of retracted or withdrawn articles, for
# records without a Crossref update link. A keyword counts only when the title ends there or goes
# on with a colon, or with "to", "for" or "of" before a colon, a quotation mark or "the article",
# "the Report" and the like. A research title that merely opens with the word is left alone:
# "Retraction of axonal branches during development", "Addendum to the theory of elastic rods",
# "Author correction behaviour in open peer review".
NOTICE_TITLE = re.compile(
    r"""^\W*(?:
        (?:author|publisher|editorial)\s+(?:corrections?|retractions?)\s*(?::|$)
      | corrections\s+and\s+clarifications\b
      | (?:partial\s+)?
        (?:corrections?|corrigend(?:um|a)|errat(?:um|a)|addend(?:um|a)|retractions?|withdrawals?)
        (?:\s+(?:note|notice))?
        \s*(?:
            :
          | $
          | (?:to|for|of)\s*(?:
                :
              | ["'\N{LEFT DOUBLE QUOTATION MARK}\N{LEFT SINGLE QUOTATION MARK}]
              | the\s+(?:article|paper|report|letter|review|perspective|research\s+article)\b
            )
        )
      | notice\s+of\s+(?:retraction|withdrawal)\b
      | (?:editorial\s+)?expression\s+of\s+concern\s*(?::|$|(?:to|for|regarding)\b)
      | (?:retracted|withdrawn)(?:\s+article)?\s*(?::|$)
    )""",
    re.IGNORECASE | re.VERBOSE,
)
WITHDRAWING_UPDATES = {"retraction", "withdrawal", "removal"}
# Notices a reader must know about before citing the paper.
SERIOUS_UPDATES = WITHDRAWING_UPDATES | {"expression_of_concern"}


def update_notices(item: dict[str, Any]) -> list[dict[str, str]]:
    """List the notices Crossref links to a paper in "updated-by"."""
    notices = []
    for update in item.get("updated-by") or []:
        kind = str((update or {}).get("type") or "").strip().lower()
        if kind:
            notices.append({"type": kind, "doi": str(update.get("DOI") or "")})
    return notices


def is_update_notice(item: dict[str, Any]) -> bool:
    """Tell whether a Crossref record is a notice about another article, or an article taken back.

    Crossref lists a correction, erratum or retraction notice as a journal article with the authors
    of the paper it updates, so neither the type filter nor the author check removes it. The record
    links to that paper in "update-to"; a retracted or withdrawn paper names its notice in
    "updated-by". Records older than those links are recognised by their title.
    """
    if item.get("update-to"):
        return True
    if any((update or {}).get("type") in WITHDRAWING_UPDATES for update in item.get("updated-by") or []):
        return True
    return bool(NOTICE_TITLE.match(clean_text(first(item.get("title")))))


def candidate_from_crossref(item: dict[str, Any], source_query: str) -> Candidate | None:
    # Crossref stores "&" in a journal title as "&amp;"; decode it so the title lists match.
    journal = canonical_journal(html.unescape(first(item.get("container-title"))))
    if not journal:
        return None
    family = journal_family(journal, item.get("DOI", "")) or ""
    start, end = pages(item)
    raw_authors = item.get("author", [])
    authors = [author_name(author) for author in raw_authors]
    authors = [author for author in authors if author]
    return Candidate(
        title=clean_text(first(item.get("title"))),
        journal=journal,
        family=family,
        year=year_from_item(item),
        y1=y1_from_item(item),
        doi=item.get("DOI", ""),
        url=item.get("URL", ""),
        volume=item.get("volume", ""),
        issue=item.get("issue", ""),
        start_page=start,
        end_page=end,
        issn=first(item.get("ISSN")),
        authors=authors,
        abstract=clean_text(item.get("abstract", "")),
        type=item.get("type", ""),
        score=float(item.get("score", 0.0) or 0.0),
        source_query=source_query,
        source_catalog="Crossref",
        author_warnings=crossref_author_warnings(raw_authors, authors),
        update_notices=update_notices(item),
    )


def crossref_headers(mailto: str | None = None) -> dict[str, str]:
    return {"User-Agent": USER_AGENT if not mailto else f"{USER_AGENT} (mailto:{mailto})"}


# Crossref's limits, read from its x-rate-limit response headers on 2026-12-06: searches, one
# request per second in the public pool and three in the polite pool; single-DOI lookups, five
# and ten. The default search interval stays within the public limit whichever pool answers.
SEARCH_INTERVAL = 1.1
LOOKUP_INTERVAL = 0.3
_last_crossref_request: float | None = None


def request_interval(args: argparse.Namespace, default: float) -> float:
    """Seconds to leave between requests: --sleep when it was given, else the default."""
    chosen = getattr(args, "sleep", None)
    return default if chosen is None else max(0.0, chosen)


def wait_for_crossref(interval: float) -> None:
    """Hold the next Crossref request until `interval` seconds have passed since the last one."""
    global _last_crossref_request
    now = time.monotonic()
    if interval and _last_crossref_request is not None:
        remaining = _last_crossref_request + interval - now
        if remaining > 0:
            time.sleep(remaining)
            now += remaining
    _last_crossref_request = now


def fetch_crossref(
    query: str,
    rows: int,
    mailto: str | None = None,
    from_year: int | None = None,
    to_year: int | None = None,
    retries: int = 2,
    filters: Sequence[str] = (),
    min_interval: float = 0.0,
) -> list[dict[str, Any]]:
    terms = ["type:journal-article", *filters]
    if from_year is not None:
        terms.append(f"from-pub-date:{from_year}-01-01")
    if to_year is not None:
        terms.append(f"until-pub-date:{to_year}-12-31")
    params = {
        "query.bibliographic": query,
        "rows": str(rows),
        "select": "DOI,title,container-title,published,published-print,published-online,issued,author,volume,issue,page,article-number,ISSN,URL,abstract,type,score,update-to,updated-by",
        "filter": ",".join(terms),
        "sort": "relevance",
        "order": "desc",
    }
    if mailto:
        params["mailto"] = mailto
    url = f"{CROSSREF_API}?{urlencode(params)}"
    req = Request(url, headers=crossref_headers(mailto))
    last_exc: Exception | None = None
    for attempt in range(1, retries + 2):
        wait_for_crossref(min_interval)
        try:
            with urlopen(req, timeout=30) as response:
                payload = json.loads(response.read().decode("utf-8"))
            return payload.get("message", {}).get("items", [])
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            if attempt <= retries:
                time.sleep(min(2 ** attempt, 8))
    raise last_exc  # type: ignore[misc]


def fetch_crossref_doi(doi: str, mailto: str | None = None) -> dict[str, Any]:
    url = f"{CROSSREF_API}/{quote(doi.strip(), safe='')}"
    if mailto:
        url = f"{url}?{urlencode({'mailto': mailto})}"
    req = Request(url, headers=crossref_headers(mailto))
    with urlopen(req, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return payload.get("message", {})


MONTHS = {
    "jan": 1,
    "feb": 2,
    "mar": 3,
    "apr": 4,
    "may": 5,
    "jun": 6,
    "jul": 7,
    "aug": 8,
    "sep": 9,
    "oct": 10,
    "nov": 11,
    "dec": 12,
}


def xml_text(element: ET.Element | None) -> str:
    if element is None:
        return ""
    return clean_text("".join(element.itertext()))


def pubmed_date(article: ET.Element) -> tuple[str, str]:
    date_node = article.find("MedlineCitation/Article/Journal/JournalIssue/PubDate")
    if date_node is None:
        date_node = article.find("MedlineCitation/Article/ArticleDate")
    year = xml_text(date_node.find("Year")) if date_node is not None else ""
    if not year and date_node is not None:
        match = re.search(r"\b(18|19|20|21)\d{2}\b", xml_text(date_node.find("MedlineDate")))
        year = match.group(0) if match else ""
    if not year:
        return "", ""
    month_text = xml_text(date_node.find("Month")) if date_node is not None else ""
    if month_text.isdigit():
        month = max(1, min(12, int(month_text)))
    else:
        month = MONTHS.get(month_text[:3].lower(), 1)
    day_text = xml_text(date_node.find("Day")) if date_node is not None else ""
    day = max(1, min(31, int(day_text))) if day_text.isdigit() else 1
    return year, f"{int(year):04d}/{month:02d}/{day:02d}"


def split_page_text(page: str) -> tuple[str, str]:
    page = clean_text(page)
    if not page:
        return "", ""
    if "-" in page:
        start, end = page.split("-", 1)
        return start.strip(), end.strip()
    return page, ""


def pubmed_authors(article: ET.Element) -> tuple[list[str], list[str]]:
    authors: list[str] = []
    warnings: list[str] = []
    author_nodes = article.findall("MedlineCitation/Article/AuthorList/Author")
    if not author_nodes:
        return [], ["No structured author list was supplied by PubMed."]
    for index, author in enumerate(author_nodes, 1):
        collective = xml_text(author.find("CollectiveName"))
        if collective:
            authors.append(endnote_corporate_author(collective))
            continue
        family = xml_text(author.find("LastName"))
        given = xml_text(author.find("ForeName")) or xml_text(author.find("Initials"))
        suffix = xml_text(author.find("Suffix"))
        if family and given:
            name_parts = [family, given]
            if suffix:
                name_parts.append(suffix)
            authors.append(", ".join(name_parts))
            continue
        incomplete = family or given
        if incomplete:
            authors.append(incomplete)
        warnings.append(
            f"Author {index} lacks a {'family name' if not family else 'given name or initials'} in PubMed metadata."
        )
    if not authors and not warnings:
        warnings.append("No usable authors were found in PubMed metadata.")
    return authors, warnings


# Words that end with a full stop of their own, after which PubMed adds none.
TITLE_END_ABBREVIATIONS = {"al", "cf", "etc", "gen", "inc", "jr", "ltd", "nov", "sp", "spp", "sr", "st", "subsp", "var"}


def pubmed_title(title: str) -> str:
    """Drop the full stop PubMed adds to an article title; one that belongs to the last word stays.

    An ellipsis keeps its dots, and so does a closing abbreviation such as "sp. nov.", "spp." or
    "U.S.". A title that ends with a single capital letter ("vitamin A.") loses the stop.
    """
    if not title.endswith(".") or title.endswith(".."):
        return title
    words = title[:-1].split()
    last = words[-1] if words else ""
    if "." in last or last.lower() in TITLE_END_ABBREVIATIONS:
        return title
    return title[:-1].rstrip()


def candidate_from_pubmed(article: ET.Element) -> Candidate | None:
    article_node = article.find("MedlineCitation/Article")
    if article_node is None:
        return None
    pmid = xml_text(article.find("MedlineCitation/PMID"))
    journal = xml_text(article_node.find("Journal/Title")) or xml_text(
        article.find("MedlineCitation/MedlineJournalInfo/MedlineTA")
    )
    title = xml_text(article_node.find("ArticleTitle"))
    if not title or not journal:
        return None
    year, y1 = pubmed_date(article)
    start_page, end_page = split_page_text(xml_text(article_node.find("Pagination/MedlinePgn")))
    doi = ""
    for identifier in article.findall("PubmedData/ArticleIdList/ArticleId"):
        if identifier.attrib.get("IdType", "").lower() == "doi":
            doi = xml_text(identifier)
            break
    if not doi:
        for identifier in article_node.findall("ELocationID"):
            if identifier.attrib.get("EIdType", "").lower() == "doi":
                doi = xml_text(identifier)
                break
    authors, warnings = pubmed_authors(article)
    abstract = " ".join(
        xml_text(node) for node in article_node.findall("Abstract/AbstractText") if xml_text(node)
    )
    # PubMed closes every article title with a full stop and writes journal titles in sentence
    # case; give both the form the Crossref records have.
    title = pubmed_title(title)
    journal = canonical_journal(journal)
    publication_types = [xml_text(node) for node in article_node.findall("PublicationTypeList/PublicationType")]
    notices = [{"type": "retraction", "doi": ""}] if "Retracted Publication" in publication_types else []
    return Candidate(
        title=title,
        journal=journal,
        family=journal_family(journal, doi) or "",
        year=year,
        y1=y1,
        doi=doi,
        url=f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else "",
        volume=xml_text(article_node.find("Journal/JournalIssue/Volume")),
        issue=xml_text(article_node.find("Journal/JournalIssue/Issue")),
        start_page=start_page,
        end_page=end_page,
        issn=xml_text(article_node.find("Journal/ISSN")),
        authors=authors,
        abstract=abstract,
        type=xml_text(article_node.find("PublicationTypeList/PublicationType")) or "journal-article",
        score=0.0,
        source_query=f"pmid:{pmid}",
        pmid=pmid,
        source_catalog="PubMed",
        author_warnings=warnings,
        update_notices=notices,
    )


def fetch_pubmed(pmids: list[str], email: str | None = None) -> list[ET.Element]:
    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "xml",
        "tool": "nature-citation",
    }
    if email:
        params["email"] = email
    request = Request(
        f"{PUBMED_EFETCH}?{urlencode(params)}",
        headers={"User-Agent": USER_AGENT if not email else f"{USER_AGENT} (mailto:{email})"},
    )
    with urlopen(request, timeout=45) as response:
        root = ET.fromstring(response.read())
    return list(root.findall("PubmedArticle"))


def dedupe(candidates: list[Candidate]) -> list[Candidate]:
    output: list[Candidate] = []
    positions: dict[str, int] = {}
    for candidate in candidates:
        if not candidate.key:
            continue
        if candidate.key not in positions:
            positions[candidate.key] = len(output)
            output.append(candidate)
            continue
        existing_index = positions[candidate.key]
        existing = output[existing_index]
        existing_quality = (not existing.author_warnings, len(existing.authors), bool(existing.doi))
        candidate_quality = (not candidate.author_warnings, len(candidate.authors), bool(candidate.doi))
        if candidate_quality > existing_quality:
            output[existing_index] = candidate
    return output


def author_integrity_issues(candidates: list[Candidate]) -> list[str]:
    issues: list[str] = []
    for candidate in candidates:
        identifier = candidate.doi or (f"PMID {candidate.pmid}" if candidate.pmid else candidate.title)
        candidate_issues = list(candidate.author_warnings)
        if not candidate.authors and not candidate_issues:
            candidate_issues.append("No authors are present.")
        for index, author in enumerate(candidate.authors, 1):
            if "," not in author and not any(issue.startswith(f"Author {index} ") for issue in candidate_issues):
                candidate_issues.append(
                    f"Author {index} is not encoded as a complete personal name or an EndNote corporate author."
                )
        for issue in candidate_issues:
            issues.append(f"{identifier}: {issue}")
    return issues


def validate_author_integrity(candidates: list[Candidate], allow_incomplete: bool = False) -> None:
    issues = author_integrity_issues(candidates)
    if not issues or allow_incomplete:
        return
    preview = "\n".join(f"  - {issue}" for issue in issues[:12])
    remainder = f"\n  - ... and {len(issues) - 12} more issue(s)" if len(issues) > 12 else ""
    raise ValueError(
        "Author metadata integrity check failed. Export was stopped so surname-only, missing, or "
        "otherwise incomplete author data is not presented as EndNote-ready. Refetch the affected "
        "records with --pmid/--pmid-file or verify them against the publisher record. Use "
        "--allow-incomplete-authors only when the limitation is intentional.\n"
        f"{preview}{remainder}"
    )


def build_ris_record(item: Candidate) -> str:
    lines: list[str] = []
    lines.append("TY  - JOUR")
    if item.title:
        lines.append(f"TI  - {ris_escape(item.title)}")
    for author in item.authors:
        lines.append(f"AU  - {ris_escape(author)}")
    if item.journal:
        lines.append(f"T2  - {ris_escape(item.journal)}")
        lines.append(f"JO  - {ris_escape(item.journal)}")
    if item.year:
        lines.append(f"PY  - {ris_escape(item.year)}")
    if item.y1:
        lines.append(f"Y1  - {ris_escape(item.y1)}")
    if item.volume:
        lines.append(f"VL  - {ris_escape(item.volume)}")
    if item.issue:
        lines.append(f"IS  - {ris_escape(item.issue)}")
    if item.start_page:
        lines.append(f"SP  - {ris_escape(item.start_page)}")
    if item.end_page:
        lines.append(f"EP  - {ris_escape(item.end_page)}")
    if item.doi:
        lines.append(f"DO  - {ris_escape(item.doi)}")
    if item.pmid:
        lines.append(f"AN  - PMID:{ris_escape(item.pmid)}")
    if item.doi_url:
        lines.append(f"UR  - {ris_escape(item.doi_url)}")
    if item.issn:
        lines.append(f"SN  - {ris_escape(item.issn)}")
    for warning in item.author_warnings:
        lines.append(f"N1  - Author metadata warning: {ris_escape(warning)}")
    # A retraction, withdrawal or expression of concern follows the record into the library.
    for line in item.notice_lines(serious_only=True):
        lines.append(f"N1  - {ris_escape(line)}")
    # The note marks a search hit nobody has read yet. A record the caller asked for by DOI or PMID
    # was chosen by the caller, and the note would follow it into the reference manager.
    if not item.requested:
        lines.append("N1  - Metadata-only candidate. Inspect abstract or publisher page before citing as support.")
    lines.append("ER  -")
    return "\n".join(lines)


def write_ris(candidates: list[Candidate], path: Path, allow_incomplete_authors: bool = False) -> None:
    validate_author_integrity(candidates, allow_incomplete=allow_incomplete_authors)
    lines: list[str] = []
    for item in candidates:
        lines.append(build_ris_record(item))
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def build_enw_record(item: Candidate) -> str:
    lines: list[str] = []
    lines.append("%0 Journal Article")
    if item.title:
        lines.append(f"%T {ris_escape(item.title)}")
    for author in item.authors:
        lines.append(f"%A {ris_escape(author)}")
    if item.journal:
        lines.append(f"%J {ris_escape(item.journal)}")
    if item.volume:
        lines.append(f"%V {ris_escape(item.volume)}")
    if item.issue:
        lines.append(f"%N {ris_escape(item.issue)}")
    if item.start_page and item.end_page:
        lines.append(f"%P {ris_escape(item.start_page)}-{ris_escape(item.end_page)}")
    elif item.start_page:
        lines.append(f"%P {ris_escape(item.start_page)}")
    if item.year:
        lines.append(f"%D {ris_escape(item.year)}")
    if item.issn:
        lines.append(f"%@ {ris_escape(item.issn)}")
    if item.doi:
        lines.append(f"%R {ris_escape(item.doi)}")
    if item.pmid:
        lines.append(f"%M PMID:{ris_escape(item.pmid)}")
    if item.doi_url:
        lines.append(f"%U {ris_escape(item.doi_url)}")
    return "\n".join(lines)


def write_enw(candidates: list[Candidate], path: Path, allow_incomplete_authors: bool = False) -> None:
    validate_author_integrity(candidates, allow_incomplete=allow_incomplete_authors)
    lines: list[str] = []
    for item in candidates:
        lines.append(build_enw_record(item))
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def build_zotero_rdf_article(item: Candidate) -> str:
    lines: list[str] = [f'    <bib:Article rdf:about={quoteattr(item.article_resource)}>']
    lines.append("        <z:itemType>journalArticle</z:itemType>")
    if item.journal:
        lines.append(f'        <dcterms:isPartOf rdf:resource={quoteattr(item.journal_resource)}/>')
    if item.authors:
        lines.append("        <bib:authors>")
        lines.append("            <rdf:Seq>")
        for author in item.authors:
            family, given = split_author_parts(author)
            lines.append("                <rdf:li>")
            lines.append("                    <foaf:Person>")
            if family:
                lines.append(f"                        <foaf:surname>{xml_escape(family)}</foaf:surname>")
            if given:
                lines.append(f"                        <foaf:givenName>{xml_escape(given)}</foaf:givenName>")
            lines.append("                    </foaf:Person>")
            lines.append("                </rdf:li>")
        lines.append("            </rdf:Seq>")
        lines.append("        </bib:authors>")
    if item.title:
        lines.append(f"        <dc:title>{xml_escape(item.title)}</dc:title>")
    date_value = zotero_date_value(item)
    if date_value:
        lines.append(f"        <dc:date>{xml_escape(date_value)}</dc:date>")
    lines.append(f"        <z:libraryCatalog>{xml_escape(item.source_catalog)}</z:libraryCatalog>")
    if item.identifier_url:
        lines.append("        <dc:identifier>")
        lines.append("            <dcterms:URI>")
        lines.append(f"                <rdf:value>{xml_escape(item.identifier_url)}</rdf:value>")
        lines.append("            </dcterms:URI>")
        lines.append("        </dc:identifier>")
    if item.doi:
        lines.append(f"        <dc:identifier>{xml_escape(f'DOI {item.doi}')}</dc:identifier>")
    if item.page_range:
        lines.append(f"        <bib:pages>{xml_escape(item.page_range)}</bib:pages>")
    lines.append(f"        <z:citationKey>{xml_escape(item.zotero_citation_key)}</z:citationKey>")
    lines.append("    </bib:Article>")
    return "\n".join(lines)


def build_zotero_rdf_journal(item: Candidate) -> str:
    lines: list[str] = [f'    <bib:Journal rdf:about={quoteattr(item.journal_resource)}>']
    if item.volume:
        lines.append(f"        <prism:volume>{xml_escape(item.volume)}</prism:volume>")
    if item.journal:
        lines.append(f"        <dc:title>{xml_escape(item.journal)}</dc:title>")
    if item.issue:
        lines.append(f"        <prism:number>{xml_escape(item.issue)}</prism:number>")
    if item.issn:
        lines.append(f"        <dc:identifier>{xml_escape(f'ISSN {item.issn}')}</dc:identifier>")
    lines.append("    </bib:Journal>")
    return "\n".join(lines)


def build_zotero_rdf_document(candidates: list[Candidate]) -> str:
    root_open = [
        "<rdf:RDF",
        *(f' xmlns:{prefix}="{uri}"' for prefix, uri in ZOTERO_RDF_NS.items()),
        ">",
    ]
    journal_map: dict[str, str] = {}
    article_blocks: list[str] = []
    for item in candidates:
        article_blocks.append(build_zotero_rdf_article(item))
        if item.journal and item.journal_resource not in journal_map:
            journal_map[item.journal_resource] = build_zotero_rdf_journal(item)
    sections = ["".join(root_open), *article_blocks, *journal_map.values(), "</rdf:RDF>"]
    return "\n".join(section for section in sections if section)


def write_zotero_rdf(candidates: list[Candidate], path: Path, allow_incomplete_authors: bool = False) -> None:
    validate_author_integrity(candidates, allow_incomplete=allow_incomplete_authors)
    path.write_text(build_zotero_rdf_document(candidates), encoding="utf-8")


def read_input_file(name: str) -> str:
    """Read a text input file the way Windows tools write it.

    The files are UTF-8. PowerShell and Notepad may put a byte-order mark at the start, which
    would stick to the first claim, DOI or PMID, and Windows PowerShell's `>` writes UTF-16
    with its own mark; both are read. Any other encoding stops with a message that says so.
    """
    data = Path(name).read_bytes()
    utf16 = data[:2] in (bytes([0xFF, 0xFE]), bytes([0xFE, 0xFF]))
    try:
        return data.decode("utf-16" if utf16 else "utf-8-sig")
    except UnicodeDecodeError:
        raise SystemExit(f"{name} is not a UTF-8 text file; save it as UTF-8 and run again.") from None


def read_text_inputs(args: argparse.Namespace) -> str:
    parts: list[str] = []
    if args.text:
        parts.extend(args.text)
    if args.text_file:
        parts.append(read_input_file(args.text_file))
    return "\n\n".join(part for part in parts if part.strip())


def read_claims(args: argparse.Namespace) -> list[tuple[str, list[str]]]:
    """Return every claim with the search queries given for it.

    On the command line a --query belongs to the --claim before it. In a claim file a line that
    starts with "query:" belongs to the claim line above it.
    """
    claims: list[tuple[str, list[str]]] = [(claim, []) for claim in args.claim or []]
    for index, query in getattr(args, "query", None) or []:
        claims[index][1].append(query)
    if args.claim_file:
        in_file = 0
        for line in read_input_file(args.claim_file).splitlines():
            line = line.strip()
            if not line:
                continue
            query_line = re.match(r"query\s*:\s*(.*)", line, flags=re.IGNORECASE)
            if not query_line:
                claims.append((line, []))
                in_file += 1
            elif not in_file:
                raise ValueError(f"{args.claim_file}: a 'query:' line must follow the claim it belongs to.")
            elif query_line.group(1):
                claims[-1][1].append(query_line.group(1))
    return claims


def read_dois(args: argparse.Namespace) -> list[str]:
    dois: list[str] = []
    if args.doi:
        dois.extend(args.doi)
    if args.doi_file:
        for line in read_input_file(args.doi_file).splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                dois.append(line)
    cleaned = []
    for doi in dois:
        doi = doi.strip()
        doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", doi, flags=re.IGNORECASE)
        if doi:
            cleaned.append(doi)
    return cleaned


def read_pmids(args: argparse.Namespace) -> list[str]:
    raw_pmids: list[str] = []
    if args.pmid:
        raw_pmids.extend(args.pmid)
    if args.pmid_file:
        for line in read_input_file(args.pmid_file).splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                raw_pmids.append(line)
    pmids: list[str] = []
    seen: set[str] = set()
    for value in raw_pmids:
        normalized = re.sub(r"^PMID\s*:\s*", "", value.strip(), flags=re.IGNORECASE)
        normalized = re.sub(r"^https?://pubmed\.ncbi\.nlm\.nih\.gov/", "", normalized, flags=re.IGNORECASE)
        normalized = normalized.strip("/ ")
        if not re.fullmatch(r"\d+", normalized):
            raise ValueError(f"Invalid PMID: {value}")
        if normalized not in seen:
            seen.add(normalized)
            pmids.append(normalized)
    return pmids


def build_segments(args: argparse.Namespace) -> list[Segment]:
    text = read_text_inputs(args)
    segments = segment_text(text, max_chars=args.segment_chars) if text else []
    for claim, queries in read_claims(args):
        cleaned = clean_text(claim)
        if cleaned:
            segments.append(
                Segment(
                    id=f"S{len(segments) + 1:03d}",
                    text=cleaned,
                    search_query=query_from_segment(cleaned),
                    order=len(segments) + 1,
                    queries=[query for query in (clean_text(item) for item in queries) if query],
                )
            )
    return segments


def search_query_in_scope(
    query: str, segment: Segment, args: argparse.Namespace, errors: list[dict[str, str]]
) -> list[Candidate]:
    """Send one query once per scope filter group and return its in-scope hits, best score first."""
    candidates: list[Candidate] = []
    for filters in crossref_scope_filters(args.scope):
        try:
            items = retry_with_backoff(
                lambda: fetch_crossref(
                    query,
                    rows=args.rows,
                    mailto=args.mailto,
                    from_year=args.from_year,
                    to_year=args.to_year,
                    retries=0,  # --max-retries alone decides how often a request is repeated
                    filters=filters,
                    min_interval=request_interval(args, SEARCH_INTERVAL),
                ),
                max_retries=args.max_retries,
            )
        except Exception as exc:  # noqa: BLE001
            errors.append({"segment_id": segment.id, "query": query, "error": str(exc)})
            continue
        for item in items:
            # A correction or retraction notice, or a retracted article, is no support for a claim.
            if is_update_notice(item):
                continue
            candidate = candidate_from_crossref(item, source_query=query)
            # A hit with no author list is a news item, erratum or research highlight; it is not
            # citable research and would stop the export at the author-integrity gate.
            if candidate and candidate.authors and in_scope(candidate.journal, args.scope, candidate.doi):
                candidates.append(candidate)
    # One query scores alike in every request, so the requests of a scope merge by score.
    candidates.sort(key=lambda candidate: candidate.score, reverse=True)
    return dedupe(candidates)


def interleave(ranked: list[list[Candidate]]) -> list[Candidate]:
    """Take the first hit of every list, then the second of every list, and so on.

    Scores of different queries are not comparable, so hits of several queries merge by rank.
    """
    merged: list[Candidate] = []
    for position in range(max((len(hits) for hits in ranked), default=0)):
        merged.extend(hits[position] for hits in ranked if position < len(hits))
    return merged


def search_segment(segment: Segment, args: argparse.Namespace) -> tuple[list[Candidate], list[dict[str, str]]]:
    """Find candidates for a segment: every explicit query first, the sentence itself as fallback."""
    errors: list[dict[str, str]] = []
    seen_queries: set[str] = set()
    segment.searched = []

    def unseen(queries: Iterable[str]) -> Iterator[str]:
        for query in queries:
            normalized_query = query.strip().lower()
            if normalized_query and normalized_query not in seen_queries:
                seen_queries.add(normalized_query)
                segment.searched.append(query)
                yield query

    ranked = [search_query_in_scope(query, segment, args, errors) for query in unseen(segment.queries)]
    candidates = dedupe(interleave(ranked))
    if not candidates:
        for query in unseen([segment.search_query, *fallback_queries_from_segment(segment.text)]):
            candidates = search_query_in_scope(query, segment, args, errors)
            if candidates:
                break
    return candidates[: args.per_segment], errors


def build_mapping(segments: list[Segment], args: argparse.Namespace) -> tuple[list[dict[str, Any]], list[Candidate], list[dict[str, str]]]:
    mapping: list[dict[str, Any]] = []
    all_candidates: list[Candidate] = []
    errors: list[dict[str, str]] = []
    for segment in segments:
        candidates, segment_errors = search_segment(segment, args)
        errors.extend(segment_errors)
        all_candidates.extend(candidates)
        mapping.append(
            {
                "segment": segment,
                "references": candidates,
                "suggested_insert_text": " ".join(candidate.citation_marker for candidate in candidates[: args.citations_per_segment]),
            }
        )
    return mapping, dedupe(all_candidates), errors


def summarize_mapping(mapping: list[dict[str, Any]], references: list[Candidate], errors: list[dict[str, str]]) -> str:
    return (
        f"segments={len(mapping)} "
        f"references={len(references)} "
        f"errors={len(errors)}"
    )


def select_references(merged: list[Candidate], requested_keys: set[str], limit: int) -> list[Candidate]:
    """Apply --max-candidates to the search hits; a record the caller asked for is always kept."""
    room = max(limit - sum(1 for candidate in merged if candidate.key in requested_keys), 0)
    selected = []
    for candidate in merged:
        if candidate.key in requested_keys:
            selected.append(candidate)
        elif room > 0:
            selected.append(candidate)
            room -= 1
    return selected


def unify_records(mapping: list[dict[str, Any]], references: list[Candidate], requested_keys: set[str]) -> None:
    """Make every artifact show one record per paper.

    A paper can be found for several segments and asked for by DOI or PMID as well, each time as
    its own object. The segment map takes the record kept for the export, and every copy of a
    requested paper is marked as requested, so the table, the report, the page and the export agree.
    """
    kept = {candidate.key: candidate for candidate in references}
    for entry in mapping:
        entry["references"] = [kept.get(candidate.key, candidate) for candidate in entry["references"]]
    for candidate in [*references, *(candidate for entry in mapping for candidate in entry["references"])]:
        candidate.requested = candidate.key in requested_keys


def warn_about_notices(references: list[Candidate]) -> None:
    """Tell the caller about every exported paper that was retracted, withdrawn or is under concern."""
    for candidate in references:
        identifier = candidate.doi or (f"PMID {candidate.pmid}" if candidate.pmid else candidate.title)
        for line in candidate.notice_lines(serious_only=True):
            print(f"Warning: {identifier}: {line[0].lower()}{line[1:]}. Check it before citing.", file=sys.stderr)


def write_export_checkpoint(
    outdir: Path,
    base_path: Path,
    export_format: str,
    references: list[Candidate],
    allow_incomplete_authors: bool = False,
) -> Path:
    partial_output = make_partial_path(base_path)
    if export_format == "enw":
        write_enw(references, partial_output, allow_incomplete_authors=allow_incomplete_authors)
    elif export_format == "ris":
        write_ris(references, partial_output, allow_incomplete_authors=allow_incomplete_authors)
    else:
        write_zotero_rdf(references, partial_output, allow_incomplete_authors=allow_incomplete_authors)
    return partial_output


def write_final_artifacts(
    mapping: list[dict[str, Any]],
    references: list[Candidate],
    outdir: Path,
    output_path: Path,
    args: argparse.Namespace,
    errors: list[dict[str, str]],
    skipped_segments: int = 0,
) -> tuple[Path, Path, Path, Path]:
    artifact_base = outdir / (output_path.stem if output_path.stem else "citation")
    json_payload = mapping_to_json(mapping, references, args, errors)
    if skipped_segments:
        json_payload["notes"].append(f"Skipped {skipped_segments} segment(s) because --max-segments was set.")
    json_path = artifact_base.with_suffix(".json")
    tsv_path = artifact_base.with_suffix(".tsv")
    report_path = artifact_base.with_suffix(".md")
    html_path = artifact_base.with_suffix(".html")
    json_path.write_text(json.dumps(json_payload, ensure_ascii=False, indent=2), encoding="utf-8")
    write_mapping_tsv(mapping, tsv_path)
    write_report(mapping, report_path, args.scope, len(references), args.format, output_path.name)
    write_html(mapping, references, outdir, html_path, output_path, args.format)
    return json_path, tsv_path, report_path, html_path


def process_segment_batches(
    segments: list[Segment],
    args: argparse.Namespace,
    outdir: Path,
    base_path: Path,
) -> tuple[list[dict[str, Any]], list[Candidate], list[dict[str, str]]]:
    batch_size = resolve_batch_size(len(segments), args)
    batches = chunk_segments(segments, batch_size)
    mapping: list[dict[str, Any]] = []
    references: list[Candidate] = []
    errors: list[dict[str, str]] = []
    if not batches:
        return mapping, references, errors

    for batch_index, batch in enumerate(batches, 1):
        print(
            f"Processing batch {batch_index}/{len(batches)}: segments {batch[0].order}-{batch[-1].order} ({len(batch)} segments)..."
        )
        batch_mapping, batch_references, batch_errors = build_mapping(batch, args)
        mapping.extend(batch_mapping)
        references = dedupe([*references, *batch_references])
        errors.extend(batch_errors)
        try:
            partial_output = write_export_checkpoint(
                outdir,
                base_path,
                args.format,
                references,
                allow_incomplete_authors=args.allow_incomplete_authors,
            )
        except ValueError as exc:
            partial_output = None
            print(f"  Checkpoint not written: {str(exc).splitlines()[0]}", file=sys.stderr)
        print(
            f"  Batch {batch_index} done: {sum(len(entry['references']) for entry in batch_mapping)} candidates, "
            f"cumulative {len(references)} unique refs."
        )
        if partial_output:
            print(f"  Checkpoint saved: {partial_output}")
    return mapping, references, errors


def fetch_doi_candidates(dois: list[str], args: argparse.Namespace) -> tuple[list[Candidate], list[dict[str, str]]]:
    candidates: list[Candidate] = []
    errors: list[dict[str, str]] = []
    for doi in dois:
        try:
            item = retry_with_backoff(
                lambda: fetch_crossref_doi(doi, mailto=args.mailto),
                max_retries=args.max_retries,
            )
        except Exception as exc:  # noqa: BLE001
            errors.append({"doi": doi, "error": str(exc)})
            continue
        candidate = candidate_from_crossref(item, source_query=f"doi:{doi}")
        if candidate:
            candidate.requested = True
            candidates.append(candidate)
        else:
            errors.append({"doi": doi, "error": "The Crossref record has no journal title; it is not a journal article."})
        pause = request_interval(args, LOOKUP_INTERVAL)
        if pause:
            time.sleep(pause)
    return dedupe(candidates), errors


def fetch_pubmed_candidates(pmids: list[str], args: argparse.Namespace) -> tuple[list[Candidate], list[dict[str, str]]]:
    candidates: list[Candidate] = []
    errors: list[dict[str, str]] = []
    for offset in range(0, len(pmids), 100):
        batch = pmids[offset : offset + 100]
        try:
            articles = retry_with_backoff(
                lambda: fetch_pubmed(batch, email=args.ncbi_email or args.mailto),
                max_retries=args.max_retries,
            )
        except Exception as exc:  # noqa: BLE001
            errors.append({"pmids": ",".join(batch), "error": str(exc)})
            continue
        returned: set[str] = set()
        for article in articles:
            candidate = candidate_from_pubmed(article)
            if candidate:
                candidate.requested = True
                candidates.append(candidate)
                if candidate.pmid:
                    returned.add(candidate.pmid)
        for missing in set(batch) - returned:
            errors.append({"pmid": missing, "error": "PubMed returned no usable journal-article metadata."})
        pause = request_interval(args, LOOKUP_INTERVAL)
        if pause and offset + 100 < len(pmids):
            time.sleep(pause)
    return dedupe(candidates), errors


def mapping_to_json(mapping: list[dict[str, Any]], references: list[Candidate], args: argparse.Namespace, errors: list[dict[str, str]]) -> dict[str, Any]:
    return {
        "scope": args.scope,
        "from_year": args.from_year,
        "to_year": args.to_year,
        "export_format": args.format,
        "segment_count": len(mapping),
        "reference_count": len(references),
        "segments": [
            {
                **entry["segment"].as_dict(),
                "suggested_insert_text": entry["suggested_insert_text"],
                "references": [candidate.as_dict() for candidate in entry["references"]],
            }
            for entry in mapping
        ],
        "references": [candidate.as_dict() for candidate in references],
        "errors": errors,
        "notes": [
            "Candidates are retrieved from Crossref and/or PubMed metadata and require abstract/full-text screening before citation.",
            "Author metadata passes a strict integrity gate unless --allow-incomplete-authors is explicitly set.",
            "Supported reference-manager exports: ENW, RIS, and Zotero RDF.",
        ],
    }


def write_mapping_tsv(mapping: list[dict[str, Any]], path: Path) -> None:
    fields = [
        "segment_id",
        "segment_order",
        "segment_text",
        "search_query",
        "suggested_insert_text",
        "citation_marker",
        "support_grade",
        "title",
        "journal",
        "family",
        "year",
        "doi",
        "pmid",
        "doi_url",
        "authors",
        "score",
        "screening_note",
    ]
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for entry in mapping:
            segment: Segment = entry["segment"]
            if not entry["references"]:
                writer.writerow(
                    {
                        "segment_id": segment.id,
                        "segment_order": segment.order,
                        "segment_text": segment.text,
                        "search_query": segment.query_label,
                        "suggested_insert_text": "",
                        "support_grade": "no candidate",
                        "screening_note": "No in-scope candidate found in Crossref metadata search.",
                    }
                )
            for candidate in entry["references"]:
                writer.writerow(
                    {
                        "segment_id": segment.id,
                        "segment_order": segment.order,
                        "segment_text": segment.text,
                        "search_query": segment.query_label,
                        "suggested_insert_text": entry["suggested_insert_text"],
                        "citation_marker": candidate.citation_marker,
                        "support_grade": candidate.support_grade,
                        "title": candidate.title,
                        "journal": candidate.journal,
                        "family": candidate.family,
                        "year": candidate.year,
                        "doi": candidate.doi,
                        "pmid": candidate.pmid,
                        "doi_url": candidate.doi_url,
                        "authors": "; ".join(candidate.authors[:10]),
                        "score": candidate.score,
                        "screening_note": candidate.screening_note,
                    }
                )


def write_report(
    mapping: list[dict[str, Any]],
    path: Path,
    scope: str,
    reference_count: int,
    export_format: str,
    output_name: str,
) -> None:
    lines = [
        "# Nature Citation Report",
        "",
        "## Search Scope",
        "",
        f"- Scope: `{scope}`",
        f"- Segments: {len(mapping)}",
        f"- Unique references exported: {reference_count}",
        "- Sources: Crossref metadata search and optional PubMed PMID retrieval",
        "- Author integrity: incomplete or surname-only structured names are blocked by default.",
        (
            "- Support grade: a search hit stays a `metadata-only candidate` until its abstract or full "
            "text is checked; a record requested by DOI or PMID is not graded."
            if mapping
            else "- Support grade: the records were requested by DOI or PMID; the script did not grade them."
        ),
        "",
        "## Segment-to-Reference Map",
        "",
    ]
    for entry in mapping:
        segment: Segment = entry["segment"]
        lines.extend([f"### {segment.id}", "", segment.text, ""])
        if entry["suggested_insert_text"]:
            lines.append(f"Suggested insert text: `{entry['suggested_insert_text']}`")
            lines.append("")
        if not entry["references"]:
            lines.extend(["- No in-scope candidate found.", ""])
            continue
        for candidate in entry["references"]:
            lines.extend(
                [
                    f"- {candidate.citation_marker} {candidate.title}. *{candidate.journal}* ({candidate.year}). {candidate.doi_url}",
                    f"  - Family: {candidate.family or 'Unclassified'}",
                    f"  - Support grade: {candidate.support_grade}",
                    *(f"  - {line}" for line in candidate.notice_lines()),
                ]
            )
        lines.append("")
    lines.extend(
        [
            "## Export",
            "",
            f"- Output file: `{output_name}`",
            f"- Format: `{export_format}` ({export_label(export_format)})",
            "- RIS is the default inspectable exchange format and imports into EndNote with Reference Manager (RIS).",
            "- ENW is suitable for EndNote tagged import when explicitly selected.",
            "- Zotero RDF is suitable for direct Zotero import.",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def rel_link(path: Path, outdir: Path) -> str:
    try:
        return html.escape(path.relative_to(outdir).as_posix())
    except ValueError:
        return html.escape(path.as_posix())


def write_html(
    mapping: list[dict[str, Any]],
    references: list[Candidate],
    outdir: Path,
    path: Path,
    export_path: Path,
    export_format: str,
) -> None:
    payload = {
        "segmentCount": len(mapping),
        "referenceCount": len(references),
        "defaultExportFormat": export_format,
        "defaultExportName": export_path.name,
        "references": [candidate.as_dict() for candidate in references],
        "segments": [
            {
                "id": entry["segment"].id,
                "order": entry["segment"].order,
                "text": entry["segment"].text,
                "query": entry["segment"].query_label,
                "suggestedInsertText": entry["suggested_insert_text"],
                "references": [candidate.as_dict() for candidate in entry["references"]],
            }
            for entry in mapping
        ],
    }
    payload_json = json.dumps(payload, ensure_ascii=False).replace("</script>", "<\\/script>")
    cards: list[str] = []
    for entry in mapping:
        segment: Segment = entry["segment"]
        refs = entry["references"]
        ref_items = []
        if refs:
            for idx, candidate in enumerate(refs, 1):
                record_json = html.escape(json.dumps(candidate.as_dict(), ensure_ascii=False))
                ref_items.append(
                    f"""
                    <article
                      class="reference"
                      data-key="{html.escape(candidate.key)}"
                      data-title="{html.escape(candidate.title)}"
                      data-journal="{html.escape(candidate.journal)}"
                      data-doi="{html.escape(candidate.doi)}"
                      data-year="{html.escape(candidate.year)}"
                      data-authors="{html.escape('; '.join(candidate.authors[:10]))}"
                      data-segment="{html.escape(segment.text)}"
                      data-record="{record_json}"
                    >
                      <div class="ref-controls">
                        <label class="check-row"><input type="checkbox"> Select</label>
                        <span class="marker">{html.escape(candidate.citation_marker)}</span>
                      </div>
                      <div class="ref-topline">
                        <span class="grade">{"not graded" if candidate.requested else "metadata-only"}</span>
                        <span>{idx} / {len(refs)}</span>
                      </div>
                      <h3>{html.escape(candidate.title)}</h3>
                      <p class="meta">{html.escape(candidate.journal)} · {html.escape(candidate.family or "Unclassified")} · {html.escape(candidate.year or "n.d.")}</p>
                      <p class="authors">{html.escape("; ".join(candidate.authors[:6]))}</p>
                      <p class="abstract">{html.escape(candidate.abstract[:380] + ('...' if len(candidate.abstract) > 380 else '')) if candidate.abstract else 'No abstract snippet available from Crossref metadata.'}</p>
                      <a href="{html.escape(candidate.doi_url)}" target="_blank" rel="noreferrer">{html.escape(candidate.doi_url)}</a>
                    </article>
                    """
                )
        else:
            ref_items.append('<p class="empty">No in-scope candidate was found for this segment.</p>')
        cards.append(
            f"""
            <section class="segment-card" id="{html.escape(segment.id)}">
              <div class="segment-head">
                <span class="segment-id">{html.escape(segment.id)} · Sentence {segment.order}</span>
                <span class="query">Query: {html.escape(segment.query_label)}</span>
              </div>
              <p class="segment-text">{html.escape(segment.text)}</p>
              <div class="insert-row">
                <span>Suggested insert</span>
                <code>{html.escape(entry["suggested_insert_text"] or "No candidate")}</code>
              </div>
              <div class="references-grid">
                {"".join(ref_items)}
              </div>
            </section>
            """
        )

    export_link = rel_link(export_path, outdir)
    export_label_text = html.escape(export_label(export_format))
    export_file_label = html.escape(export_path.name)
    doc = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Nature Citation Browser</title>
  <style>
    :root {{
      --ink: #1f1f1f;
      --muted: #5f6368;
      --paper: #f8f9fa;
      --panel: #ffffff;
      --line: #dadce0;
      --accent: #1a73e8;
      --accent-2: #d93025;
      --soft: #e8f0fe;
      --soft-2: #f1f3f4;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      color: var(--ink);
      background: var(--paper);
      font-family: Arial, Helvetica, sans-serif;
      line-height: 1.45;
    }}
    header {{
      padding: 26px clamp(16px, 4vw, 40px) 16px;
      border-bottom: 1px solid var(--line);
      background: var(--panel);
    }}
    h1 {{
      margin: 0 0 8px;
      font-size: clamp(28px, 3vw, 42px);
      font-weight: 500;
      letter-spacing: 0;
    }}
    .subhead {{
      max-width: 980px;
      margin: 0;
      color: var(--muted);
      font-size: 15px;
    }}
    .toolbar {{
      display: grid;
      grid-template-columns: 260px minmax(0, 1fr) auto;
      gap: 14px;
      align-items: start;
      padding: 16px clamp(16px, 4vw, 40px);
      background: var(--panel);
      border-bottom: 1px solid var(--line);
      position: sticky;
      top: 0;
      z-index: 8;
    }}
    .toolbar a, .toolbar button, .toolbar input, .toolbar select {{
      appearance: none;
      border: 1px solid var(--line);
      background: var(--panel);
      color: var(--ink);
      border-radius: 20px;
      padding: 10px 14px;
      font: 500 14px Arial, Helvetica, sans-serif;
      text-decoration: none;
    }}
    .toolbar button, .toolbar a {{
      cursor: pointer;
    }}
    .toolbar button.primary, .toolbar a.primary {{
      background: var(--accent);
      border-color: var(--accent);
      color: white;
    }}
    .filters {{
      display: grid;
      gap: 10px;
    }}
    .filter-group {{
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      align-items: center;
    }}
    .search-input {{
      width: 100%;
    }}
    .summary-strip {{
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
    }}
    .pill {{
      border: 1px solid var(--line);
      border-radius: 999px;
      padding: 9px 12px;
      background: var(--soft-2);
      font-size: 13px;
    }}
    .layout {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) 320px;
      gap: 18px;
      padding: 22px clamp(16px, 4vw, 40px) 48px;
    }}
    main {{
      display: grid;
      gap: 14px;
      align-content: start;
    }}
    aside {{
      position: sticky;
      top: 124px;
      align-self: start;
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 16px;
      box-shadow: 0 2px 8px rgba(60, 64, 67, 0.12);
    }}
    .segment-card {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 18px 20px;
      box-shadow: 0 1px 4px rgba(60, 64, 67, 0.12);
    }}
    .segment-head {{
      display: flex;
      gap: 12px;
      align-items: start;
      justify-content: space-between;
      flex-wrap: wrap;
      margin-bottom: 10px;
    }}
    .segment-id {{
      background: var(--soft);
      color: var(--accent);
      border-radius: 999px;
      padding: 5px 10px;
      font-size: 12px;
      font-weight: 700;
    }}
    .query {{
      color: var(--muted);
      font-size: 12px;
      max-width: 780px;
    }}
    .segment-text {{
      margin: 0 0 14px;
      font-size: 18px;
    }}
    .insert-row {{
      display: grid;
      gap: 6px;
      margin: 12px 0 16px;
      padding: 12px;
      background: var(--soft);
      border-radius: 10px;
    }}
    .insert-row span {{
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
    }}
    code {{
      white-space: normal;
      font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 14px;
    }}
    .references-grid {{
      display: grid;
      gap: 12px;
    }}
    .reference {{
      border: 1px solid var(--line);
      border-radius: 12px;
      padding: 14px 16px;
      background: #fff;
    }}
    .ref-topline {{
      display: flex;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 8px;
      font-size: 12px;
    }}
    .marker {{
      color: var(--accent);
      font-weight: 800;
    }}
    .grade {{
      color: var(--accent-2);
      font-weight: 800;
    }}
    .ref-controls {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 10px;
    }}
    .check-row {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 13px;
      color: var(--muted);
    }}
    h3 {{
      margin: 0 0 8px;
      font-size: 19px;
      line-height: 1.35;
      font-weight: 500;
    }}
    .meta, .authors, .empty {{
      margin: 0 0 8px;
      color: var(--muted);
      font-size: 14px;
    }}
    .reference a {{
      color: var(--accent);
      overflow-wrap: anywhere;
      font-size: 14px;
      font-weight: 500;
    }}
    .abstract {{
      margin: 8px 0 0;
      color: #3c4043;
      font-size: 14px;
    }}
    .hidden {{
      display: none !important;
    }}
    .modal-overlay {{
      position: fixed;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 14px;
      background: rgba(20, 33, 31, 0.42);
      backdrop-filter: blur(3px);
      z-index: 20;
    }}
    .modal-overlay.is-hidden {{
      display: none;
    }}
    .modal-panel {{
      border: 1px solid var(--ink);
      border-radius: 8px;
      width: min(680px, calc(100vw - 28px));
      box-shadow: 0 16px 40px rgba(60, 64, 67, 0.28);
      background: var(--panel);
      color: var(--ink);
    }}
    .modal-inner {{
      padding: 24px;
    }}
    .modal-inner h2 {{
      margin: 0 0 10px;
      font-size: 28px;
    }}
    .stats {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
      margin: 18px 0;
    }}
    .stat {{
      border: 1px solid var(--line);
      border-radius: 10px;
      padding: 14px;
      background: var(--soft-2);
    }}
    .stat b {{
      display: block;
      font-size: 30px;
      line-height: 1;
    }}
    .modal-actions {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 16px;
    }}
    .modal-actions a, .modal-actions button {{
      border: 1px solid var(--accent);
      background: var(--accent);
      color: #fffdf8;
      border-radius: 20px;
      padding: 10px 12px;
      font: 700 14px Arial, Helvetica, sans-serif;
      text-decoration: none;
      cursor: pointer;
    }}
    .modal-actions button {{
      background: var(--panel);
      color: var(--accent);
    }}
    .selection-title {{
      margin: 0 0 10px;
      font-size: 16px;
      font-weight: 700;
    }}
    .selection-meta {{
      margin: 0 0 14px;
      color: var(--muted);
      font-size: 13px;
    }}
    .selection-list {{
      display: grid;
      gap: 10px;
      margin-bottom: 14px;
      max-height: 48vh;
      overflow: auto;
    }}
    .selection-item {{
      border: 1px solid var(--line);
      border-radius: 10px;
      padding: 10px;
      background: var(--soft-2);
    }}
    .selection-item h4 {{
      margin: 0 0 6px;
      font-size: 14px;
      font-weight: 600;
    }}
    .selection-item p {{
      margin: 0;
      color: var(--muted);
      font-size: 12px;
    }}
    .empty-state {{
      color: var(--muted);
      font-size: 14px;
      padding: 12px;
      border: 1px dashed var(--line);
      border-radius: 10px;
      background: var(--soft-2);
    }}
    @media (max-width: 680px) {{
      .stats {{ grid-template-columns: 1fr; }}
      .segment-head {{ align-items: flex-start; }}
    }}
    @media (max-width: 1040px) {{
      .toolbar {{
        grid-template-columns: 1fr;
      }}
      .summary-strip {{
        justify-content: flex-start;
      }}
      .layout {{
        grid-template-columns: 1fr;
      }}
      aside {{
        position: static;
      }}
    }}
  </style>
</head>
<body>
  <header>
    <h1>Nature Citation Browser</h1>
    <p class="subhead">Scholar-style browsing for strict Nature/CNS-family candidates. Filter by year, compare related hits, choose the references you actually want, then download them as RIS, ENW, or Zotero RDF.</p>
  </header>
  <nav class="toolbar">
    <div class="filters">
      <input id="queryFilter" class="search-input" type="text" placeholder="Filter by title, journal, DOI, author, or segment text">
      <div class="filter-group">
        <label for="yearFrom">From year</label>
        <input id="yearFrom" type="number" min="1900" max="2100" placeholder="2019">
        <label for="yearTo">To year</label>
        <input id="yearTo" type="number" min="1900" max="2100" placeholder="2026">
        <button id="applyFilters" type="button">Apply filters</button>
        <button id="clearFilters" type="button">Clear</button>
      </div>
      <div class="filter-group">
        <label class="check-row"><input id="selectedOnly" type="checkbox"> Show selected only</label>
      </div>
    </div>
    <div class="summary-strip">
      <span class="pill"><strong id="visibleCount">0</strong> visible</span>
      <span class="pill"><strong id="selectedCount">0</strong> selected</span>
      <span class="pill"><strong>{payload["segmentCount"]}</strong> segments</span>
    </div>
    <div class="summary-strip">
      <button id="openSummary" type="button">Guide</button>
      <label for="downloadFormat">Format</label>
      <select id="downloadFormat">
        <option value="ris">RIS</option>
        <option value="enw">ENW</option>
        <option value="zotero-rdf">Zotero RDF</option>
      </select>
      <a class="primary" id="downloadSelected" href="{export_link}" download="{export_file_label}">Download selected / all</a>
    </div>
  </nav>
  <div class="layout">
    <main id="results">
      {"".join(cards)}
    </main>
    <aside>
      <h2 class="selection-title">Selected references</h2>
      <p class="selection-meta">Tick the references you want. The download button exports the selection in the chosen format. If nothing is selected, it exports all references.</p>
      <div id="selectionList" class="selection-list"></div>
      <div id="selectionEmpty" class="empty-state">No references selected yet.</div>
    </aside>
  </div>
  <div class="modal-overlay" id="summaryModal" aria-hidden="false">
    <div class="modal-panel" role="dialog" aria-modal="true" aria-labelledby="summaryTitle">
      <div class="modal-inner">
        <h2 id="summaryTitle">Ready to review citations</h2>
        <p>This page behaves more like a compact Scholar browser: filter by year, browse related results, select the citations you trust, and download them as ENW, RIS, or Zotero RDF.</p>
        <div class="stats">
          <div class="stat"><b>{payload["segmentCount"]}</b><span>segments</span></div>
          <div class="stat"><b>{payload["referenceCount"]}</b><span>unique references</span></div>
        </div>
        <p class="meta">Important: these are still metadata-level candidates. Selection is your decision, not an automatic validity guarantee.</p>
        <div class="modal-actions">
          <a href="{export_link}" download>Download original {export_label_text} file</a>
          <button id="closeSummary" type="button" onclick="document.getElementById('summaryModal').classList.add('is-hidden'); document.getElementById('summaryModal').setAttribute('aria-hidden', 'true');">Start browsing</button>
        </div>
      </div>
    </div>
  </div>
  <script id="citationData" type="application/json">{payload_json}</script>
  <script>
    const data = JSON.parse(document.getElementById('citationData').textContent);
    const modal = document.getElementById('summaryModal');
    const closeSummary = document.getElementById('closeSummary');
    const openSummary = document.getElementById('openSummary');
    const yearFromInput = document.getElementById('yearFrom');
    const yearToInput = document.getElementById('yearTo');
    const queryFilterInput = document.getElementById('queryFilter');
    const selectedOnlyInput = document.getElementById('selectedOnly');
    const applyFiltersButton = document.getElementById('applyFilters');
    const clearFiltersButton = document.getElementById('clearFilters');
    const visibleCount = document.getElementById('visibleCount');
    const selectedCount = document.getElementById('selectedCount');
    const selectionList = document.getElementById('selectionList');
    const selectionEmpty = document.getElementById('selectionEmpty');
    const downloadSelected = document.getElementById('downloadSelected');
    const downloadFormat = document.getElementById('downloadFormat');
    const selectedMap = new Map();
    let currentDownloadUrl = null;

    downloadFormat.value = data.defaultExportFormat || 'ris';

    function showModal() {{
      if (modal) {{
        modal.classList.remove('is-hidden');
        modal.setAttribute('aria-hidden', 'false');
      }}
    }}
    function hideModal() {{
      if (modal) {{
        modal.classList.add('is-hidden');
        modal.setAttribute('aria-hidden', 'true');
      }}
    }}
    window.addEventListener('DOMContentLoaded', showModal);
    openSummary.addEventListener('click', showModal);
    closeSummary.addEventListener('click', hideModal);
    modal.addEventListener('click', (event) => {{
      if (event.target === modal) {{
        hideModal();
      }}
    }});

    function revokeDownloadUrl() {{
      if (currentDownloadUrl) {{
        URL.revokeObjectURL(currentDownloadUrl);
        currentDownloadUrl = null;
      }}
    }}

    function selectedItems() {{
      return Array.from(selectedMap.values());
    }}

    function exportItems() {{
      const items = selectedItems();
      return items.length ? items : (data.references || []);
    }}

    function buildEnw(items) {{
      return items.map((item) => item.enw_record).join('\\n\\n');
    }}

    function buildRis(items) {{
      return items.map((item) => item.ris_record).join('\\n\\n');
    }}

    function buildZoteroRdf(items) {{
      const journals = new Map();
      const articles = [];
      for (const item of items) {{
        if (item.zotero_rdf_article) {{
          articles.push(item.zotero_rdf_article);
        }}
        if (item.journal_resource && item.zotero_rdf_journal && !journals.has(item.journal_resource)) {{
          journals.set(item.journal_resource, item.zotero_rdf_journal);
        }}
      }}
      const header = [
        '<rdf:RDF',
        ' xmlns:rdf="{ZOTERO_RDF_NS["rdf"]}"',
        ' xmlns:z="{ZOTERO_RDF_NS["z"]}"',
        ' xmlns:dcterms="{ZOTERO_RDF_NS["dcterms"]}"',
        ' xmlns:bib="{ZOTERO_RDF_NS["bib"]}"',
        ' xmlns:foaf="{ZOTERO_RDF_NS["foaf"]}"',
        ' xmlns:dc="{ZOTERO_RDF_NS["dc"]}"',
        ' xmlns:prism="{ZOTERO_RDF_NS["prism"]}"',
        '>',
      ].join('');
      return [header, ...articles, ...journals.values(), '</rdf:RDF>'].join('\\n');
    }}

    function exportFileName(format, hasSelection) {{
      const base = hasSelection ? 'selected-references' : 'all-references';
      if (format === 'ris') return `${{base}}.ris`;
      if (format === 'zotero-rdf') return `${{base}}.rdf`;
      return `${{base}}.enw`;
    }}

    function updateDownloadLink() {{
      const items = exportItems();
      const format = downloadFormat.value || 'enw';
      const hasSelection = selectedItems().length > 0;
      let content = '';
      if (format === 'ris') {{
        content = buildRis(items);
      }} else if (format === 'zotero-rdf') {{
        content = buildZoteroRdf(items);
      }} else {{
        content = buildEnw(items);
      }}
      revokeDownloadUrl();
      currentDownloadUrl = URL.createObjectURL(new Blob([content], {{ type: 'text/plain;charset=utf-8' }}));
      downloadSelected.href = currentDownloadUrl;
      downloadSelected.download = exportFileName(format, hasSelection);
    }}

    function updateSelectedPanel() {{
      selectionList.innerHTML = '';
      const items = selectedItems();
      selectedCount.textContent = String(items.length);
      if (!items.length) {{
        selectionEmpty.classList.remove('hidden');
      }} else {{
        selectionEmpty.classList.add('hidden');
      }}
      for (const item of items) {{
        const wrapper = document.createElement('div');
        wrapper.className = 'selection-item';
        wrapper.innerHTML = `<h4>${{item.title}}</h4><p>${{item.journal}} · ${{item.year || 'n.d.'}}</p>`;
        selectionList.appendChild(wrapper);
      }}
      updateDownloadLink();
    }}

    function yearPass(year) {{
      const fromYear = Number(yearFromInput.value || 0);
      const toYear = Number(yearToInput.value || 0);
      const y = Number(year || 0);
      if (fromYear && (!y || y < fromYear)) return false;
      if (toYear && (!y || y > toYear)) return false;
      return true;
    }}

    function queryPass(text) {{
      const needle = queryFilterInput.value.trim().toLowerCase();
      if (!needle) return true;
      return text.toLowerCase().includes(needle);
    }}

    function applyFilters() {{
      let totalVisible = 0;
      document.querySelectorAll('.segment-card').forEach((card) => {{
        let visibleRefs = 0;
        card.querySelectorAll('.reference').forEach((ref) => {{
          const title = ref.dataset.title || '';
          const journal = ref.dataset.journal || '';
          const doi = ref.dataset.doi || '';
          const authors = ref.dataset.authors || '';
          const segmentText = ref.dataset.segment || '';
          const year = ref.dataset.year || '';
          const key = ref.dataset.key || '';
          const searchText = `${{title}} ${{journal}} ${{doi}} ${{authors}} ${{segmentText}}`;
          const matches = yearPass(year) && queryPass(searchText) && (!selectedOnlyInput.checked || selectedMap.has(key));
          ref.classList.toggle('hidden', !matches);
          if (matches) visibleRefs += 1;
        }});
        const noRefsMessage = card.querySelector('.empty');
        if (noRefsMessage) {{
          const matches = !selectedOnlyInput.checked && queryPass(card.dataset.segment || '');
          noRefsMessage.classList.toggle('hidden', !matches);
          card.classList.toggle('hidden', !matches);
          if (matches) totalVisible += 1;
          return;
        }}
        card.classList.toggle('hidden', visibleRefs === 0);
        totalVisible += visibleRefs;
      }});
      visibleCount.textContent = String(totalVisible);
    }}

    document.querySelectorAll('.reference').forEach((ref) => {{
      const checkbox = ref.querySelector('input[type="checkbox"]');
      checkbox.addEventListener('change', () => {{
        const key = ref.dataset.key;
        const record = JSON.parse(ref.dataset.record);
        if (checkbox.checked) {{
          selectedMap.set(key, record);
        }} else {{
          selectedMap.delete(key);
        }}
        updateSelectedPanel();
        applyFilters();
      }});
    }});

    applyFiltersButton.addEventListener('click', applyFilters);
    downloadFormat.addEventListener('change', updateDownloadLink);
    clearFiltersButton.addEventListener('click', () => {{
      yearFromInput.value = '';
      yearToInput.value = '';
      queryFilterInput.value = '';
      selectedOnlyInput.checked = false;
      applyFilters();
    }});
    queryFilterInput.addEventListener('input', applyFilters);
    selectedOnlyInput.addEventListener('change', applyFilters);
    yearFromInput.addEventListener('change', applyFilters);
    yearToInput.addEventListener('change', applyFilters);
    updateSelectedPanel();
    applyFilters();
  </script>
</body>
</html>
"""
    path.write_text(doc, encoding="utf-8")


class QueryAction(argparse.Action):
    """Record each --query with the position of the --claim it follows."""

    def __call__(self, parser, namespace, values, option_string=None):
        claims = getattr(namespace, "claim", None) or []
        if not claims:
            parser.error("--query must come after the --claim it belongs to")
        queries = getattr(namespace, self.dest, None) or []
        queries.append((len(claims) - 1, values))
        setattr(namespace, self.dest, queries)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Segment text and export strict Nature/CNS-family citations for EndNote or Zotero.")
    parser.add_argument("--text", action="append", help="Manuscript text to segment and cite. Can be repeated.")
    parser.add_argument("--text-file", help="UTF-8 manuscript text file.")
    parser.add_argument("--claim", action="append", help="Single claim to treat as one segment. Can be repeated.")
    parser.add_argument(
        "--query",
        action=QueryAction,
        metavar="TERMS",
        help="Search terms for the --claim before it, used in place of the claim sentence. Repeat for several queries per claim.",
    )
    parser.add_argument(
        "--claim-file",
        help="UTF-8 text file with one claim per line. A line starting with 'query:' gives search terms for the claim above it.",
    )
    parser.add_argument("--doi", action="append", help="Known DOI to fetch and export. Can be repeated.")
    parser.add_argument("--doi-file", help="UTF-8 text file with one DOI per line.")
    parser.add_argument("--pmid", action="append", help="Known PubMed PMID to fetch and export. Can be repeated.")
    parser.add_argument("--pmid-file", help="UTF-8 text file with one PMID per line.")
    parser.add_argument("--scope", choices=["cns", "nature", "science", "cell", "flagship"], default="cns")
    parser.add_argument("--output-file", help="Reference output file path, typically ending in .enw, .ris, or .rdf.")
    parser.add_argument("--outdir", help="Optional directory for outputs. If omitted, uses the output file parent or current directory.")
    parser.add_argument("--format", choices=EXPORT_FORMAT_CHOICES, help="Reference export format: enw, ris, or zotero-rdf. Inferred from --output-file when omitted.")
    parser.add_argument("--with-artifacts", action="store_true", help="Also generate JSON/TSV/report/HTML review artifacts.")
    parser.add_argument("--rows", type=int, default=30, help="Rows per Crossref request. Requests are already confined to the journal scope.")
    parser.add_argument("--per-segment", type=int, default=3, help="Maximum candidates to keep per segment.")
    parser.add_argument("--citations-per-segment", type=int, default=2, help="Markers to include in suggested insert text.")
    parser.add_argument("--segment-chars", type=int, default=700, help="Split paragraphs longer than this many characters.")
    parser.add_argument(
        "--max-candidates",
        type=int,
        default=80,
        help="Maximum deduplicated references to export. Records requested with --doi or --pmid are always kept; search hits fill the rest.",
    )
    parser.add_argument("--max-segments", type=int, help="Limit the number of segments processed in a single run.")
    parser.add_argument("--batch-size", type=int, help="Process segments in batches of this size.")
    parser.add_argument("--max-retries", type=int, default=2, help="Maximum retry count for Crossref requests.")
    parser.add_argument("--from-year", type=int, help="Earliest publication year.")
    parser.add_argument("--to-year", type=int, help="Latest publication year.")
    parser.add_argument("--mailto", help="Email for Crossref polite pool.")
    parser.add_argument("--ncbi-email", help="Contact email sent to NCBI E-utilities for PMID requests.")
    parser.add_argument(
        "--allow-incomplete-authors",
        action="store_true",
        help="Export despite missing/surname-only author metadata. Disabled by default to protect EndNote imports.",
    )
    parser.add_argument(
        "--sleep",
        type=float,
        help=f"Seconds between requests. Default: {SEARCH_INTERVAL} for Crossref searches, {LOOKUP_INTERVAL} for DOI and PMID lookups.",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    try:
        segments = build_segments(args)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    dois = read_dois(args)
    try:
        pmids = read_pmids(args)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    if not segments and not dois and not pmids:
        print(
            "Provide --text, --text-file, --claim, --claim-file, --doi, --doi-file, --pmid, or --pmid-file.",
            file=sys.stderr,
        )
        return 2

    output_path = Path(args.output_file).expanduser().resolve() if args.output_file else None
    if args.outdir:
        outdir = Path(args.outdir).expanduser().resolve()
    elif output_path:
        outdir = output_path.parent
    else:
        outdir = Path.cwd().resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    args.format = normalize_export_format(args.format) if args.format else infer_export_format(output_path)

    # Derive a meaningful base name from input text when no explicit output file was given
    raw_text = read_text_inputs(args)
    name_base = slug_from_text(raw_text) if not args.output_file else None

    if output_path is None:
        output_path = outdir / export_filename(args.format, base=name_base or "references")

    segments, skipped_segments = limit_segments(segments, args.max_segments or 0)
    mapping, references, errors = process_segment_batches(segments, args, outdir, output_path)
    doi_candidates, doi_errors = fetch_doi_candidates(dois, args)
    errors.extend(doi_errors)
    pubmed_candidates, pubmed_errors = fetch_pubmed_candidates(pmids, args)
    errors.extend(pubmed_errors)
    requested_keys = {candidate.key for candidate in [*doi_candidates, *pubmed_candidates]}
    references = select_references(dedupe([*references, *doi_candidates, *pubmed_candidates]), requested_keys, args.max_candidates)
    unify_records(mapping, references, requested_keys)

    if (dois or pmids) and not references:
        print("No requested DOI/PMID records could be retrieved; no export was written.", file=sys.stderr)
        for error in errors[:5]:
            print(f"  - {error}", file=sys.stderr)
        return 4

    try:
        if args.format == "enw":
            write_enw(references, output_path, allow_incomplete_authors=args.allow_incomplete_authors)
        elif args.format == "ris":
            write_ris(references, output_path, allow_incomplete_authors=args.allow_incomplete_authors)
        else:
            write_zotero_rdf(references, output_path, allow_incomplete_authors=args.allow_incomplete_authors)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 3
    warn_about_notices(references)
    # The checkpoint this run wrote after every batch has served its purpose once the export exists.
    # A run without searches wrote none, so a checkpoint found there belongs to another run.
    if segments:
        make_partial_path(output_path).unlink(missing_ok=True)

    if args.with_artifacts:
        artifact_base = outdir / name_base if name_base else outdir / "citation"
        json_path, tsv_path, report_path, html_path = write_final_artifacts(
            mapping,
            references,
            outdir,
            output_path,
            args,
            errors,
            skipped_segments=skipped_segments,
        )
        print(f"Artifacts: {html_path}, {tsv_path}, {json_path}, {report_path}")

    print(f"Reference output: {output_path}")
    print(f"Export format: {args.format} ({export_label(args.format)})")
    print(f"Unique references exported: {len(references)}")
    if skipped_segments:
        print(f"Segments skipped: {skipped_segments}")
    if errors:
        detail = "; see the JSON artifact for details" if args.with_artifacts else ""
        print(f"Encountered {len(errors)} retrieval error(s){detail}.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
