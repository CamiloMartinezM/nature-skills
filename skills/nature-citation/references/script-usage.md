# Script usage and long-article strategy

Open this reference when running `scripts/nature_citation.py` or when the input is long enough to need batching. It expands step 3 of the workflow.

## Running the script

The script needs one package outside the Python standard library, `defusedxml`, which reads PubMed's XML safely. Install it once for the Python you run the script with, from the skill folder: `python -m pip install -r requirements.txt`. Without it the script stops at once and names the package.

Start with `scripts/nature_citation.py` when internet access is available:

```bash
python scripts/nature_citation.py \
  --text "PASTE MANUSCRIPT TEXT HERE" \
  --scope cns \
  --outdir /tmp/nature-citation \
  --format ris \
  --with-artifacts
```

The script confines every Crossref request to the scope: Nature Portfolio and the Science family by DOI prefix (`10.1038`, `10.1126`), Cell Press and `--scope flagship` by exact journal title together with the publisher's prefix, because other publishers run journals called `Device` and `Structure`. It then keeps only the titles in its own lists, among them the earlier titles of those journals (`Nature Structural Biology`, `Chemistry & Biology`; see `journal-scope.md`), and leaves out two kinds of hit that cannot support a claim: records with no author list in Crossref (news items, research highlights), and correction, erratum and retraction notices together with retracted or withdrawn articles, which Crossref lists as ordinary journal articles. A paper that has a published correction stays in; read the correction when you check the paper. `--scope cns`, the default, needs two requests per query: one for Nature Portfolio and the Science family, one for Cell Press.

With `--text`, each sentence is searched as written. For claims, supply the search terms yourself. A claim file holds one claim per line, with its queries on the lines below it:

```text
Garnet-type Li7La3Zr2O12 is a promising solid electrolyte for all-solid-state lithium batteries.
query: garnet Li7La3Zr2O12 solid electrolyte lithium battery
query: LLZO lithium-ion conductor
```

### Useful options

- `--text-file manuscript.txt`: read long text from a file.
- `--claim "CLAIM TEXT"` or `--claim-file claims.txt`: treat each claim as a segment.
- `--query "SEARCH TERMS"`: search these terms for the `--claim` before it, in place of the claim sentence. Repeat it for 2-4 queries per claim. Hits of the queries are merged by rank; the sentence is searched only when they find nothing in scope.
- `--doi 10.xxxx/xxxxx` or `--doi-file dois.txt`: export known DOI records after screening. A record you ask for is exported whatever journal it is in, as long as Crossref gives it a journal title; a DOI without one is reported and left out. Its RIS entry carries no `Metadata-only candidate` note; only search hits carry that note. If the paper was retracted or withdrawn, or is under an expression of concern, the script prints a warning and puts the notice in the RIS entry.
- `--pmid 12345678` or `--pmid-file pmids.txt`: fetch the complete ordered author list and journal metadata directly from PubMed. Prefer this route for biomedical records when Crossref lacks given names or a consortium author. For a journal in its lists the script writes the title the way Crossref does (`Nature Communications`, not PubMed's `Nature communications`), and it drops the full stop PubMed adds to article titles.
- `--scope nature`: Nature Portfolio-style journals only.
- `--scope flagship`: Nature, Science, and Cell only.
- `--from-year 2018 --to-year 2026`: constrain publication dates.
- `--rows 40`: rows per Crossref request; the default is 30. Raise it only for very broad topics.
- `--per-segment 3`: number of citation candidates to keep per segment.
- `--max-retries 2`: retry transient Crossref failures before skipping a query.
- `--format ris|enw|zotero-rdf`: export format. RIS is the default. If omitted and `--output-file` is set, infer from suffix.
- `--output-file references.ris`: where the export goes. A relative name is taken from the current folder, not from `--outdir`; give the folder in the name (`out/accepted.ris`) to keep the export beside the artifacts.
- `--citations-per-segment 2`: how many of a segment's candidates the suggested in-text citation names; the default is 2, so a segment with three candidates lists all three but suggests two.
- `--mailto you@example.com`: use Crossref's polite pool.
- `--ncbi-email you@example.com`: identify repeated PubMed E-utilities requests.
- `--allow-incomplete-authors`: bypass the default author-integrity block. Use only when an incomplete record is intentional; warning notes remain in the export.
- `--batch-size 10`: process segments in batches of N. After each batch the script saves the references found so far as `<name>.partial.<ext>` beside the export, and removes that file once the export is written. The file remains only when a run is interrupted or the export is stopped, so the work done is not lost.
- `--max-segments 20`: only process the first N segments. Useful for testing or section-by-section workflows.
- `--sleep 2`: seconds between requests, retries included. By default a search waits 1.1 s, which stays within the one search request per second that Crossref's public pool accepts, and a DOI or PMID lookup waits 0.3 s. Crossref's polite pool accepts three searches per second, so `--sleep 0.4` is enough with `--mailto`. Raise the value if requests fail with HTTP 429.

## Long-article strategy

When the input text is longer than roughly 3000 characters (about 10+ segments), switch to a batched workflow to avoid timeout, context overflow, or incomplete results:

1. **Auto-detect length.** Count segments after segmentation. If there are more than 10 segments, switch to batch mode automatically.
2. **Split by section.** Prefer splitting at paragraph double-line breaks or explicit section headings (`Introduction`, `Results`, etc.) so each batch is a coherent unit, not arbitrary sentence groups.
3. **Process each batch independently.** Run the script once per batch using `--batch-size` or `--max-segments`, OR split the text externally and call the script once per chunk. Each call writes its own intermediate export file.
4. **Merge results at the end.** After all batches finish, combine the intermediate files into one final export. Deduplicate by DOI.
5. **Minimize inline analysis.** For long articles, do NOT write detailed support-grade notes for every single segment inline. Instead:
   - Write a compact summary table (segment ID → best candidate → support grade).
   - Point the user to the HTML visualization for full browsing.
   - Only elaborate on segments where no candidate was found or evidence is contradictory.

### Quick guide

| Segments | Strategy |
|---|---|
| 1–10 | Run once, full inline analysis is fine. |
| 11–25 | Use `--batch-size 10`. Write a compact summary table. Point to HTML. |
| 26+ | Split by section. Run script per section with `--batch-size 10`. Compact summary + HTML only. |

For long texts, prefer the HTML browser for review and selection instead of relying only on inline notes.

## Repairing incomplete author metadata

If the script reports an author-integrity failure, do not manually expand initials or guess names. Supply a PMID instead:

```bash
python scripts/nature_citation.py \
  --pmid-file pmids.txt \
  --format ris \
  --output-file references.ris \
  --ncbi-email you@example.com
```

The PubMed path retains personal given names or initials, suffixes, and collective authors. If PubMed is unavailable or the record is not indexed, verify the complete ordered author list against the publisher page before export.
