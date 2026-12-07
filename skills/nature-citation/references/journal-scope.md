# Journal Scope

The script accepts explicit journal names, never a `Nature `, `npj ` or `Communications ` prefix
alone. Its local lists are conservative, not an exhaustive or permanently current portfolio
directory. Verify missing or renamed titles on the publisher's official pages before updating the
lists. The Nature Portfolio lists follow the series pages under
[About our journals](https://www.nature.com/nature-portfolio/about-journals), read on 2026-12-06;
the npj snapshot is in `data/npj-journals.json`, from the
[official npj Series directory](https://www.nature.com/nature-portfolio/about-journals/npj-series).
Unknown names remain outside the automated scope until verified.

A title matches whatever its case, spacing or punctuation, so PubMed's `Nature communications` and
`Nature reviews. Cancer` are recognised. The script also knows the ten accepted journals that PubMed
writes with a place or an abbreviation, such as `Science (New York, N.Y.)` and `Current biology : CB`.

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
Former titles are not in the lists either, for example `Nature Structural Biology`,
`Nature Clinical Practice Oncology` and `npj Aging and Mechanisms of Disease`: a paper
published under one of them is not returned.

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
