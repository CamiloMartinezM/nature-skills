# Nature Downloader Refactor: Reference Source Research

Date: 2026-07-15

## Scope and versions

This note studies only the two primary source repositories the user specified. It does not discuss the current Nature Downloader implementation and does not modify existing code.

- `ShZhao27208/Aut_Sci_Download`: studied at commit [`5e0de4c`](https://github.com/ShZhao27208/Aut_Sci_Download/tree/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2) (commit dated 2026-06-29), focusing on the CNKI/FSSO/WebVPN route. The repository is MIT licensed. [Project manifest](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/pyproject.toml#L1-L12) [License](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/LICENSE#L1-L20)
- `kermitt2/article_dataset_builder`: studied at commit [`920fe29`](https://github.com/kermitt2/article_dataset_builder/tree/920fe298a81061e8a26d55d13829ccb6deb6501c) (commit dated 2023-10-03), focusing on OA discovery, the download waterfall, recovery, and output. The repository is Apache-2.0 licensed; package version 0.2.6. [setup.py](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/setup.py#L3-L28) [License](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/LICENSE#L1-L12)

Conclusion first: the former is a useful reference for the boundaries of an "institutional authorization session adapter"; the latter for a pipeline of "OA candidate discovery + strong-identifier normalization + state persistence + multi-downloader fallback". Neither should be copied wholesale.

## 1. The CNKI route in Aut_Sci_Download

### 1.1 Authentication and entry points

The repository abstracts CNKI institutional access into two modes:

1. `fsso`: the user first signs in at `https://fsso.cnki.net` through university SSO/CARSI, then exports browser cookies to a local JSON file; requests still go directly to `kns.cnki.net`.
2. `webvpn`: the user signs in to the university WebVPN and exports cookies; CNKI URLs are then rewritten into university WebVPN proxy URLs.

The README requires the user to sign in and export cookies themselves; the cookie file defaults to `~/.aut-sci-download/fsso_cookies.json` or `webvpn_cookies.json`. [Authentication notes](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/README.md#L135-L142) At runtime it creates a `requests.Session`, sets a browser User-Agent, language, and optional proxy, and loads cookie name/value/domain/path from the JSON into the session. [Session construction](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L70-L102)

WebVPN is not browser automation: it encrypts the original hostname with AES-128-CFB and splices it into the university proxy URL; host, key, and iv come from configuration or the institution table. [URL conversion](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/webvpn_crypto.py#L14-L58) Both modes share the downstream search and download logic; only `_resolve_url` changes the URL. [Mode adapter](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L105-L116)

Worth borrowing:

- Separate "the user completes institutional login" from "the skill reuses the authorized session"; the skill never collects a username or password.
- Use one `InstitutionSession`/`AccessTransport` interface to isolate direct FSSO access from WebVPN rewriting, so the download flow never sees institution-specific differences.
- Provide an explicit `status`/`check` command that reports actionable errors — missing cookies, expired cookies, unconfigured WebVPN — before searching or downloading.

Not directly reusable:

- Plaintext cookie JSON and plaintext WebVPN key/iv configuration have no permission hardening, keychain integration, or automatic rotation. A refactor should at minimum restrict local file permissions and treat cookies explicitly as sensitive credentials.
- `check_session` treats any HTTP 200 whose body contains `cnki` as valid, so anonymous pages and error pages can be mistaken for authorized institutional access; the login-redirect check also inspects only a few URL substrings. [Session check](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L119-L142)
- The AES WebVPN URL scheme depends on a specific vendor or university implementation; the default `wrdvpnisthebest!` is not a general protocol. It must be probed or configured per institution and cannot be claimed to cover every university.

### 1.2 Metadata identification and the search entry point

The search flow first GETs the CNKI search page to establish or supplement session cookies, then POSTs a `QueryJson` to `/kns8s/brief/grid` with the search field fixed to subject `SU`, language Chinese, and a page size of at most 50. [Search request](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L145-L222)

From the returned HTML the primary parser extracts title, authors, source, year, and detail URL from the result table, plus `filename` and `dbcode` from the URL query parameters. When the structured CSS selectors fail it falls back to regex matching of old and new detail links, but the fallback result loses authors, source, and year. [Result parsing](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L245-L335)

Worth borrowing:

- Do not decide the download target from the title alone; keep CNKI's own `filename + dbcode + detail_url` as strong locating information.
- Result parsing should have a primary parser plus a fallback parser for older pages, and should explicitly flag "fields incomplete after fallback".

Not directly reusable:

- `KuaKuCode`, `productStr`, CSS selectors, and URL formats are page internals that break whenever CNKI changes its markup. They belong inside a testable provider adapter and must not leak into the top-level router.
- The implementation has no disambiguation scoring over DOI, title, author, and year, and never confirms among several same-titled results. Nature Downloader needs its own normalized literature entity with a confidence score.
- When `filename` is absent, `_extract_filename` treats the `v` parameter as the filename. That assumption is unverified and should not be relied on as a strong identifier. [Extraction logic](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L317-L335)

### 1.3 Download decisions and failure fallback

A single download first checks whether a local `cnki_<id>.pdf` exists and is at least 10 KB, returning the cache on a hit. Otherwise it visits the newer `kcms2` detail page, falling back to the older `kcms/detail/detail.aspx` on HTTP 404. [Detail page and cache](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L338-L403)

Download links are searched in the detail HTML in this priority order: current `bar.cnki.net` PDF, classic PDF button, action-area PDF, `bar.cnki.net` CAJ, classic CAJ, and any `bar.cnki.net order` link. [Link priority](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L406-L459)

Finally it GETs the download link and checks status code, file header (PDF/CAJ), suspected login pages, and a minimum size; CAJ changes the extension, and a successful result returns file path, size, and format. [File download](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/cnki_download.py#L462-L501)

Worth borrowing:

- New/old detail-page fallback, PDF-first with CAJ second, login-page detection, magic-number validation, a size floor, and an idempotent cache are all sound provider-internal strategies.
- A download result should return structured provenance: provider, access mode, format, byte count, final file path, and error type.

Not directly reusable:

- The current validation has a clear hole: content that is neither PDF nor CAJ but larger than 10 KB is still written as `.pdf` and marked successful. Nature Downloader must keep "HTTP succeeded" and "file is valid" strictly separate.
- The cache is decided by path and a 10 KB threshold alone, never revalidating the magic header and carrying no metadata sidecar, so a stale error page can be cached permanently.
- Link extraction depends on specific DOM text and internal domains, and handles none of: JavaScript-generated links, CAPTCHAs, download quotas, concurrency limits, or insufficient entitlement scope.
- Reading the whole `resp.content` into memory does not suit large files; stream to a temporary file, validate, then rename atomically.

### 1.4 Output and dependencies

The default output directory is `~/papers` and the config directory is `~/.aut-sci-download`; the project declares only three core dependencies: `requests`, `pycryptodome`, and `beautifulsoup4`. [Config defaults](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/config.py#L16-L18) [Dependencies](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/pyproject.toml#L7-L12)

Its config layer puts API keys in `.env` and ordinary settings in `config.json` — a workable seed of the "separate sensitive from ordinary configuration" idea — but both remain plain files with no permission or key-storage mechanism. [Config writes](https://github.com/ShZhao27208/Aut_Sci_Download/blob/5e0de4cf68ab48dce8763fe7ca76a6f29874afc2/scripts/config.py#L85-L143)

## 2. The OA route in article_dataset_builder

### 2.1 Purpose, entry points, and authentication

This project is not a tool for downloading one paper per conversation; it is a bulk OA dataset harvester driven by DOI/PMID/PMCID/CORD-19 lists, and it also does metadata aggregation, PDF retrieval, optional TEI conversion, thumbnails, and S3 output. [Project purpose](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/Readme.md#L4-L38)

The entry point is a local list file — one DOI, PMID, or PMCID per line, or a CORD-19 CSV — not natural language, title search, or a browser session. [Input types](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/Readme.md#L8-L13) External-service authentication is mostly the Unpaywall/Crossref contact email plus optional S3 credentials; OA discovery itself uses no publisher subscription credentials. [Config sample](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/config.json)

What this means for Nature Downloader: borrow only the OA subsystem. Do not embed a whole dataset builder into an interactive skill, and do not let it stand in for non-OA publisher APIs or the user's institutional authorization.

### 2.2 Metadata identification and normalization

DOIs are stripped of two common DOI URL prefixes, trimmed, and lowercased. [DOI cleaning](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1368-L1373) Metadata is requested from biblio-glutton first; if the DOI lookup fails it falls back to Crossref and drops the very large reference list. [Metadata lookup](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L286-L336)

Each entry gets an internal UUID, and LMDB maps DOI/PMID/PMCID/internal ID to the same entry; the metadata record also stores stage state such as `has_valid_oa_url`, `has_valid_pdf`, and `has_valid_tei`. [Identifier mapping](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L737-L804) [State fields](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1441-L1453)

Worth borrowing:

- Build one unified literature entity before downloading; input identifiers, canonical DOI, PMID/PMCID, and publisher identifiers all map to the same internal record.
- Split stages such as "OA URL identified", "valid PDF downloaded", and "supplementary material downloaded" into independent states so recovery is idempotent.
- Decouple metadata sources from full-text sources: Crossref and aggregators answer "what is this paper", Unpaywall and PMC answer "where is the OA file".

Not directly reusable:

- The README itself flags the default public biblio-glutton instance as unreliable; it is not a required Nature Downloader dependency. [Service notes](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/Readme.md#L94-L108)
- The README says Crossref alone is used when biblio-glutton is unconfigured, but the code returns `None` immediately on empty configuration. The metadata fallback must be implemented and tested independently.
- `getUUIDByStrongIdentifier` returns raw LMDB bytes while the caller later treats it as a string and calls `.encode()`, so the existing "resume processed entries" path carries a type risk. [Dedup call](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L558-L567) [Return implementation](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1133-L1140)

### 2.3 OA download decisions

The project actually uses a candidate waterfall rather than simply "call Unpaywall and stop":

1. A specific Elsevier COVID OA local mirror mapping (DOI/PII).
2. A valid PDF already present in an older data directory.
3. When a PMCID exists, check the PMC OA file list first and use the NIH FTP archive.
4. When a DOI exists, call Unpaywall live: prefer `best_oa_location.url_for_pdf`, then try the PMC special case and other `oa_locations`.
5. If still nothing, use the `oaLink` already present in the aggregated metadata record.

The main decision chain is in [`processTask`](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L889-L945); Unpaywall candidate selection is in [`unpaywalling_doi`](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L207-L234). The official PMC OA file list is downloaded on first run and indexed into a local LMDB, after which any PMCID maps directly to an archive URL. [PMC index](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L157-L205)

Worth borrowing:

- OA status must not be inferred from a DOI prefix or a publisher name; base it on live OA location data and trusted repository mappings.
- One paper can have several legitimate OA candidates. Keep the candidate list along with host/repository, version, license, and whether the link is a direct PDF, then score and choose.
- Preferring the PMC archive for a PMCID is valuable because the archive may contain both PDF and JATS/NXML, which also gives a clean extension point for supplementary material and structured full text.

Not directly reusable:

- The code returns only the first URL matching its heuristic, keeping no record of all candidates, version (published/accepted/submitted), host type, license, or the reason for the choice.
- `best_oa_location` can be empty, yet a later `elif` dereferences it directly; the caller swallows the exception with a bare `except`, losing the diagnostic.
- The project claims fair use covers non-redistributable articles, but "downloadable" does not mean "redistributable". Nature Downloader must record personal access, OA status, and redistribution licence separately rather than inheriting that ambiguity. [Project statement](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/Readme.md#L15-L15)

### 2.4 Downloader fallback and validity checks

For a chosen URL the project tries, in order: `wget` then urllib FTP for FTP URLs; then `cloudscraper`, then `requests`, and finally `wget` again for non-FTP. [Download waterfall](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1468-L1492) After downloading it uses `python-magic` to check whether the MIME type is `application/pdf` rather than trusting the extension. [Validity check](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1425-L1439) For a PMC `.tar.gz` it extracts the first PDF and NXML and then cleans up the archive. [PMC archive](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1617-L1675)

Worth borrowing:

- Split "candidate URL selection" from "transport implementation fallback" into two layers; the same OA URL can be attempted over plain HTTP, a site-specific adapter, or browser access.
- Every transfer must land in a temporary file, be validated by content and MIME type, and be cleaned up on failure; treat a PMC archive as its own bundle type.
- Persisting failure state allows an explicit retry instead of repeating metadata parsing and every candidate from scratch each time. [Failure rerun](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1328-L1359)

Not directly reusable:

- Many requests use `verify=False`; do not copy that.
- `wget` is invoked by string-concatenating the URL and running with `shell=True`, which is a command-injection surface; a refactor should use an argument array or a pure library call. [wget implementation](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1530-L1583)
- cloudscraper's recursive redirect call omits `filename`, so that fallback branch is itself defective. [cloudscraper implementation](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1494-L1528)
- Cloudflare bypass, randomized User-Agents, and indiscriminate retries are not a general OA strategy. Respect site terms, rate limits, and robots/API conventions, and hand cases that need a real user session to controlled web access.

### 2.5 State, output, and dependencies

The project keeps entries and identifier mappings in two LMDB stores and controls thread-pool batches with `batch_size`; the README warns that excessive concurrency can get you blocked by OA sites. [Batching](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L530-L575) [Concurrency notes](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/Readme.md#L110-L110)

Each record produces UUID-named PDF and JSON files, plus optional NXML, TEI, thumbnails, and annotations; local storage is a UUID-sharded directory tree that can also be uploaded to S3. A line-delimited JSON metadata dump and a `map.json` catalogue can be emitted too. [Per-record output](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1024-L1038) [File management](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L1041-L1131) [catalogue](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/article_dataset_builder/harvest.py#L396-L437)

Core Python dependencies are boto3, python-magic, lmdb, tqdm, requests, cloudscraper, and BeautifulSoup; optional processing also needs system `wget`, ImageMagick, GROBID, and Pub2TEI. [Dependencies](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/setup.py#L14-L28) [System dependencies](https://github.com/kermitt2/article_dataset_builder/blob/920fe298a81061e8a26d55d13829ccb6deb6501c/Readme.md#L40-L57)

For an interactive Nature Downloader, borrow the state model and the provenance sidecar rather than importing a whole LMDB/S3/GROBID dataset stack. A single download can use a lightweight manifest; consider SQLite or a queue only for batch mode.

## 3. Unified design principles distilled from both

### 3.1 Routing and provider layering

The top-level router should only classify, and hold no site-specific detail:

```text
Normalize the request
  -> Identify language (Chinese/English) and strong identifiers
  -> Chinese: CNKI institution provider
  -> English: OA resolver
       -> Confirmed OA: OA candidate pipeline
       -> Not OA: publisher credential provider / web access
  -> User explicitly asked for SI: supplementary-material pipeline
```

CNKI's URL encryption and DOM selectors, and the OA route's Unpaywall/PMC special cases, all stay inside their own provider.

### 3.2 A unified download record

Both repositories expose the same problem: returning only a file path is not enough. Emit a manifest per paper containing at least:

- the original request, and canonical DOI/PMID/PMCID/CNKI filename/dbcode;
- language, the OA determination, and when the evidence was gathered;
- the chosen provider, candidate URLs, final URL, and access mode (public OA / institutional authorization / API / web access);
- file SHA-256, MIME type, byte count, and whether it is a PDF, CAJ, or bundle;
- licence and version information, when the source provides it;
- whether SI was explicitly requested, which attachments were found, and which were downloaded;
- a typed error for each failure, plus the next actionable step.

### 3.3 Failure categories worth keeping

- `credentials_missing`: an API key/token or institutional cookie is required;
- `session_expired`: the institutional session is no longer valid;
- `not_entitled`: login works but the institution has no entitlement to that resource;
- `oa_not_found`: no public OA candidate was found, which does not mean the paper does not exist;
- `metadata_ambiguous`: the title/author match is not unique;
- `download_link_changed`: the page exists but the parser cannot find the link;
- `challenge_required`: a CAPTCHA or interactive challenge; hand off to web access;
- `invalid_content`: HTTP 200 but the content is not the target file;
- `rate_limited`: back off rather than immediately switching to a random User-Agent;
- `si_not_requested`: SI was found but product rules say not to download it.

## 4. Final trade-offs

| Mechanism | How much to borrow | Rationale |
|---|---:|---|
| A unified CNKI FSSO/WebVPN transport seam | High | Isolates institutional-authorization differences from the download flow |
| User signs in, skill reuses the cookie | Medium-high | Never touches passwords, but credential storage and session validation must be strengthened |
| CNKI old/new detail pages with PDF/CAJ priority | Medium | Workable as a first provider-internal version, but needs ongoing testing and stricter validation |
| Identifying the target paper from Chinese keywords alone | Low | No disambiguation and no strong-identifier confirmation |
| Unpaywall + PMC + other OA location candidate waterfall | High | The right basic direction for OA discovery |
| LMDB strong-identifier mapping and stage state | Medium-high | Good idea; an interactive skill can start with a lighter manifest or SQLite |
| Multi-transport fallback + MIME validation | High | But rewrite the implementation; do not copy `verify=False`, shell wget, and similar details |
| Taking all of article_dataset_builder as a dependency | Low | Too heavy, dated, dataset-oriented, and carrying the implementation defects identified above |
| Downloading or processing SI by default | Reject | The product rule is that the SI pipeline runs only on an explicit user request |

The most important boundary: `article_dataset_builder` supplies OA-harvesting ideas, not a "non-OA publisher API download" capability; the CNKI route in `Aut_Sci_Download` supplies a session-reuse example, and is no evidence of reliability across every institution, every CNKI page, or every entitlement state.
