# Core principles (citation)

Use this skill to turn manuscript text into a defensible citation export:

- segmented text with citation candidates for each segment
- a reference-manager import file in `.enw`, `.ris`, or Zotero `.rdf`
- conservative evidence notes explaining whether each candidate truly supports the segment

## Default scope

Interpret journal scope from the user's wording, but keep the filter strict:

- `Nature series`: search Nature Portfolio first. Include `Nature`, `Nature [field]`, `Nature Reviews [field]`, `Nature Protocols`, `Nature Communications`, `Communications [field]`, `Nature Progress [field]`, the `npj` journals, and `Scientific Reports`, `Scientific Data` and `Scientific Reviews`.
- `CNS`: search `Cell`, `Nature`, and `Science` plus their major sister journals.
- `CNS and sister journals`: search only accepted flagship and subjournal titles in Nature Portfolio, the AAAS Science family, and Cell Press.
- `Flagship only`: restrict to the flagship journals `Nature`, `Science`, and `Cell`.

Do not treat merely related journals as in-scope. A title is valid only if it is in the accepted publisher-family whitelist or clearly matches the official naming pattern for that family. If the user needs an exhaustive or submission-critical boundary, verify current official journal pages before finalizing because journal portfolios change. The exact boundary and official source notes are in `references/journal-scope.md`.

## Source hierarchy

Use sources in this order:

1. Structured bibliographic metadata: Crossref, PubMed/NCBI E-utilities, DOI metadata.
2. Publisher pages: `nature.com`, `science.org`, `cell.com`, and official journal pages.
3. Full text or abstract pages, if accessible.
4. Secondary databases such as Google Scholar, Semantic Scholar, Web of Science, or Scopus only as discovery aids, not as the sole support basis.

Prefer structured APIs for metadata and publisher pages for claim verification. If metadata and publisher page disagree, preserve the DOI and journal-page facts and flag the discrepancy.

If a publisher page gives the built-in fetch tools no article text (`nature.com` sends automated requests to a login page), read the abstract from PubMed or Europe PMC first; both are free and need no key. A request that follows redirects, such as `curl -L <article URL>`, does reach a `nature.com` article page, whose `dc.description` meta tag holds the abstract. For the full text, or when the paper is in neither, Firecrawl can read a page that needs JavaScript when available: the `firecrawl_scrape` MCP tool, or `firecrawl scrape <url> --only-main-content` from the Firecrawl CLI with `FIRECRAWL_API_KEY` set. Check that the result holds the abstract or article body; if it does not, use the browser tools and record the gap.

With `SPECSTREAM_API_KEY` set, SpecStream Extract can read the same pages and open-access PDFs: `POST https://api.specstream.ai/v1/extract` with `{"urls": ["<url>"]}`, text in `data.results[].text`. Use the text only when `status` is `ok`, and run the same abstract or body check. If `read_from` is `archive`, the text is a stored copy dated by `captured_at`: cite that date or confirm the claim on the live page.

## Search quality rules

- Prefer precision over volume. A useful answer is usually 3-8 candidates, not 50 loosely related papers.
- Use exact phrase searches only for distinctive terms; otherwise use concept terms and synonyms.
- Check journal identity. Many journals contain the word "nature" but are not Nature Portfolio journals.
- Treat citation count as a tie-breaker, not evidence of support.
- Capture retractions, corrections, and expressions of concern when visible in Crossref or publisher metadata. The script already leaves correction and retraction notices and retracted articles out of its search results; a corrected paper, or one under an expression of concern, still appears, with the notices Crossref links to it listed in the JSON and the report, so check the publisher page. A retracted paper you ask for by DOI is exported with a warning.
- Date-sensitive topics require current searching and an explicit search date.
- For medical, clinical, or safety claims, search current literature and state that citations do not replace clinical guidance or systematic review.

## Source notes

This skill is based on public bibliographic APIs and official publisher/import documentation: Crossref REST API and filters, NCBI E-utilities, EndNote RIS import options, Nature Portfolio, AAAS Science journals, and Cell Press portfolio descriptions. Verify pages at use time when exact journal coverage or current import behavior matters.
