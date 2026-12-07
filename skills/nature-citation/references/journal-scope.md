# Journal Scope

## Contents

- [Default families](#default-families)
- [Earlier titles](#earlier-titles)
- [Flagship-only scope](#flagship-only-scope)
- [Official source notes](#official-source-notes)

The script accepts explicit journal names, never a `Nature `, `npj ` or `Communications ` prefix
alone. Its local lists are conservative, not an exhaustive or permanently current portfolio
directory. Verify missing or renamed titles on the publisher's official pages before updating the
lists. The Nature Portfolio lists follow the series pages under
[About our journals](https://www.nature.com/nature-portfolio/about-journals), read on 2026-12-06;
the npj snapshot is in `data/npj-journals.json`, from the
[official npj Series directory](https://www.nature.com/nature-portfolio/about-journals/npj-series).
Unknown names remain outside the automated scope until verified.

A title matches word for word, whatever its case or punctuation, so PubMed's `Nature communications`
and `Nature reviews. Cancer` are recognised, while `Biotechnology` is not `Bio/Technology`. The script
also knows the thirteen spellings that PubMed writes with a place, an abbreviation or another
addition, such as `Science (New York, N.Y.)` and `Current biology : CB`.

## Default families

### Nature Portfolio

Include:

- `Nature`
- the Nature research journals, such as `Nature Medicine`, `Nature Biotechnology`,
  `Nature Methods`, `Nature Materials`, `Nature Genetics`
- the `Nature Reviews` journals and `Nature Protocols`
- `Nature Communications`
- the eleven `Communications` journals, such as `Communications Materials`,
  `Communications Physics` and `Communications Biology`
- the `Nature Progress` journals
- explicitly listed `npj` journals
- the Scientific series: `Scientific Reports`, `Scientific Data`, `Scientific Reviews`

Be careful with unrelated titles that include the common word "nature" or "communications".
Regional editions such as `Nature India` are not in scope. Neither are titles that only contain
the word (`ISME Communications`, `Humanities and Social Sciences Communications`), nor society
or partner journals that share the `10.1038` DOI prefix (`Leukemia`, `British Dental Journal`).
Earlier titles of these journals are in scope; see [Earlier titles](#earlier-titles).

### Science family

Include by default:

- `Science`
- `Science Advances`
- `Science Translational Medicine`
- `Science Signaling`
- `Science Immunology`
- `Science Robotics`

The AAAS Science Partner Journal program is not included by default unless the user asks for partner
journals or broader AAAS coverage.

### Cell Press

Include the flagship `Cell`, the Cell Press research journals (for example `Neuron`, `Immunity`,
`Joule`, `Chem`, `Matter`, `iScience`, `Device`, `Newton`), the Cell Reports titles, and the
sixteen Trends review journals. The local script recognizes the titles in its exact-title lists;
other titles stay out of scope until they are added. Partner and society journals published with
Cell Press (`Molecular Therapy`, `Stem Cell Reports`, `Biophysical Journal` and others) and the
broad-scope `Heliyon` are left out; `The Innovation` is the one partner journal accepted.

Because Cell Press launches and reorganizes titles over time, verify official pages for exhaustive
coverage or a current journal list.

## Earlier titles

Three kinds of earlier title are accepted beside the current ones:

- a title that a journal of the lists carried before, with its papers registered under the
  family's DOI prefix;
- `Nature New Biology` and `Nature Physical Science`, the two further parts in which `Nature`
  itself was issued from 1971 to 1973;
- `npj Schizophrenia`, an npj journal until it left the series under a new title.

The record keeps the title the paper was published under, because a reference names the journal
as it was called then. The titles were read on 2026-12-07 from the predecessor links of
[Springer Nature's title list for nature.com](https://metadata.springernature.com/metadata/kbart)
and the preceding titles of the NLM Catalog, and each occurs in Crossref records under the
publisher's DOI prefix.

| Earlier title | Years | Current title |
| --- | --- | --- |
| `Bio/Technology` | 1983-1996 | `Nature Biotechnology` |
| `Nature New Biology`, `Nature Physical Science` | 1971-1973 | `Nature`, which absorbed both |
| `Nature Structural Biology` | 1994-2003 | `Nature Structural & Molecular Biology` |
| `Nature Clinical Practice Cardiovascular Medicine` | 2004-2009 | `Nature Reviews Cardiology` |
| `Nature Clinical Practice Endocrinology & Metabolism` | 2005-2009 | `Nature Reviews Endocrinology` |
| `Nature Clinical Practice Gastroenterology & Hepatology` | 2004-2009 | `Nature Reviews Gastroenterology & Hepatology` |
| `Nature Clinical Practice Nephrology` | 2005-2009 | `Nature Reviews Nephrology` |
| `Nature Clinical Practice Neurology` | 2005-2009 | `Nature Reviews Neurology` |
| `Nature Clinical Practice Oncology` | 2004-2009 | `Nature Reviews Clinical Oncology` |
| `Nature Clinical Practice Rheumatology` | 2005-2009 | `Nature Reviews Rheumatology` |
| `Nature Clinical Practice Urology` | 2004-2009 | `Nature Reviews Urology` |
| `npj Aging and Mechanisms of Disease` | 2015-2021 | `npj Aging` |
| `npj Schizophrenia` | 2015-2021 | `Schizophrenia`, which is not in the npj Series directory and stays out |
| `Science's STKE` | 1999-2007 | `Science Signaling` |
| `Chemistry & Biology` | 1994-2015 | `Cell Chemical Biology` |
| `Immunology Today` | 1980-2000 | `Trends in Immunology` |
| `Molecular Medicine Today` | 1995-2000 | `Trends in Molecular Medicine` |
| `Parasitology Today` | 1985-2000 | `Trends in Parasitology` |

An earlier title is never a flagship title. Crossref files 22 papers of January 2001, the first
issue of `Trends in Parasitology`, as `Parasitology Today`; they are accepted under that title. Two
misspelt titles in Crossref records are read as the titles they stand for:
`Natural Structural Biology` (13 records) and `Bio/Tecnology` (1 record).

Related titles that stay out:

- `Folding and Design`, a separate journal that `Structure` absorbed in 1999. The title
  `Structure` carried in 1999 and 2000, `Structure with Folding & Design`, needs no entry:
  Crossref and PubMed file those years under `Structure`.
- `Primary Care Respiratory Journal`, `Heritage Science` and `Climate Action`, the titles three
  npj journals carried before they joined the npj Series. Their papers were published outside
  Nature Portfolio, most of them under other DOI prefixes (`10.1186` for `Heritage Science`,
  `10.1007` for `Climate Action`).
- `Schizophrenia`, the current title of the former `npj Schizophrenia`: the npj Series directory
  does not list it.
- `Nature Reports Climate Change`, which the publisher's title list names as the predecessor of
  `Nature Climate Change`. It was a news and commentary site, and a single Crossref record
  carries its title.
- `Nature Precedings`, a preprint server, and `Science of Aging Knowledge Environment`, which no
  accepted journal continues.

## Flagship-only scope

Use only:

- `Nature`
- `Science`
- `Cell`

This is appropriate when the user says "flagship only", "main journals", or explicitly excludes
subjournals.

## Official source notes

- Crossref REST API can retrieve scholarly metadata, search works, and filter exact fields such as
  `container-title` and `issn`.
- NCBI E-utilities provide structured access to PubMed and other Entrez databases; observe request
  frequency guidance.
- EndNote documents `Reference Manager (RIS)` as an import option for RIS files.
- Nature Portfolio, AAAS, and Cell Press official pages should be checked when exact current journal
  coverage matters.
