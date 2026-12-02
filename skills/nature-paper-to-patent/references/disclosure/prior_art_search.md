# Online Prior-Art Search (Step 5)

> CNIPA search terms must be Simplified Chinese at run time: they are query strings sent
> to a Chinese database. The examples below name each term by its English meaning. The 1.1
> search description is written in English, like the rest of the deliverable.

## Contents

- [When it is mandatory](#when-it-is-mandatory)
- [Search channels (CNIPA gazette first, WebSearch as fallback)](#search-channels-cnipa-gazette-first-websearch-as-fallback)
- [Analysis requirements](#analysis-requirements)
- [Note-taking habits](#note-taking-habits)

## When it is mandatory

Run it **before or during** generation of the full disclosure. The search conclusions go
into chapter one **1.1 Prior art** and the **differentiation argument** against this case.

## Search channels (**CNIPA gazette first, WebSearch as fallback**)

### A. China patent publication gazette (**preferred**, official site)

1. **Site**: [CNIPA China Patent Publication Gazette](http://epub.cnipa.gov.cn/) (**only** `epub.cnipa.gov.cn`).
2. **Tool** (this skill's `scripts/disclosure/`): **`cnipa_epub_search.py`** — performs the
   gazette search and result parsing in **one step** (Playwright gets past the site WAF).
   Result-page HTML is **processed in memory and never written to disk**. On success the
   terminal shows **`EPUB_NOTE:`** (ASCII, for example `html_bytes=… disk=0`) and a single
   **`EPUB_HITS_JSON:`** line (a JSON array of title, publication number, link,
   **`abstract`**, and more).
3. **CNIPA search terms (mandatory at generation time, before assembling the Bash command)**

   - **Splitting is the agent's job**: while **generating or constructing the command**,
     distil **2–8 search units** highly relevant to this case from its technical solution,
     patent points, or the user's topic. Separate them with **ASCII spaces only**, then pass
     them to `cnipa_epub_search.py`. Each unit should be a **semantically meaningful block**:
     a technical term, a noun phrase, a verb-noun compound (the Chinese terms for "batch
     scheduling" or "heterogeneous scheduling"), or a fixed industry collocation. **Do not**
     split into over-fine single characters or vague two-character generics (the Chinese words
     for "search", "enhancement", "system", or "method" on their own), and **do not** stitch
     unrelated words into one string.
   - **Never** pass **one long space-free Chinese sentence** as the **only** argument (for
     example, do not write `".../cnipa_epub_search.py" "<the Chinese for 'knowledge-base retrieval-augmented large language model' as one unbroken string>"`). In the
     gazette's single input box a long string is treated as one AND-ed sentence and **very
     often returns zero hits**.
   - **When the agent runs it**: pass **one search unit per `Bash` round** (one term block per
     invocation); **2–8 units means 2–8 separate calls**. **Never** pass several term blocks
     as multiple argv values to `cnipa_epub_search.py` in a single tool call. The script does
     support multi-term in-process merging, but that is **for local or manual use only**; the
     agent must **split into separate processes** to bound runtime and reduce the risk of a
     single long Playwright chain timing out in the IDE or terminal.
   - Illustration (substitute this case's terms; **three calls, one term each**):

     ```bash
     python3 …/cnipa_epub_search.py "<the Chinese term for 'knowledge base'>"
     python3 …/cnipa_epub_search.py "<the Chinese term for 'retrieval augmentation'>"
     python3 …/cnipa_epub_search.py "<the Chinese term for 'large language model'>"
     ```

   - **The script does not** tokenize or split long Chinese automatically. If you genuinely
     need one whole-sentence AND search, use **`cnipa_epub_crawler.py`** with a single sentence.

4. **How to run it** (Step 5 **tries this first**, after reading this file):

   ```bash
   pip install -r scripts/disclosure/requirements-cnipa.txt
   python -m playwright install chromium
   # Agent: run once per search unit from the previous section (first round shown)
   python3 scripts/disclosure/cnipa_epub_search.py "<term A in Simplified Chinese>"
   ```

   - **Merging is the agent's job**: parse the JSON array after the **single**
     **`EPUB_HITS_JSON:`** line on **stdout** for each call, then deduplicate and merge in
     reasoning keyed on **`pub_number`** (falling back to **`link`**, then a title prefix), to
     get **one** combined table before writing the search notes and 1.1.
   - When **`cnipa_epub_search.py`** is given several terms manually, it splits on whitespace,
     queries each segment in-process, and deduplicates (**stderr** may show **`EPUB_MERGE:`**).
     That is unrelated to the agent's **multiple-call** strategy.
   - On success **stdout is a single line**: **`EPUB_HITS_JSON:`** plus the JSON array (UTF-8,
     including Chinese `abstract` values). **`EPUB_MERGE:`**, **`EPUB_NOTE:`**, and
     **`EPUB_HINT:`** go to **stderr** as **ASCII** (so PowerShell does not treat Chinese
     stderr as an error stream). Take **the stdout JSON line as authoritative** for hits;
     never fall back to WebSearch unnecessarily because stderr or terminal encoding made it
     look like a miss. For Windows encoding and PowerShell notes see
     **`references/disclosure/tooling.md`** (`chcp 65001` / `PYTHONUTF8=1`; do not overuse `2>&1`).
   - Write the **verifiable** publication numbers, titles, and **CNIPA detail links** from the
     JSON into the search notes and 1.1 (see "**`abstract` is mandatory**" below).
   - **Fallback conditions** (any one sends you to **B**): non-zero exit, timeout, no
     Playwright, **`EPUB_HITS_JSON` is an empty array**, or entries that manual review shows
     are plainly off-topic.

5. **The `abstract` field (CNIPA entries; mandatory use)**

   When an item in **`EPUB_HITS_JSON`** carries a non-empty **`abstract`** (parsed from the
   gazette result page), that **patent** must additionally obey:

   - **Mandatory use**: the **summary of its technical solution, application scenario, and
     limitations** in the search notes and disclosure **1.1** must be written **only after
     reading and understanding that `abstract` in full**. **Never** invent solution points
     from the title, publication number, or URL alone, and never write anything contradicting
     the abstract.
   - **Understand it fully**: before writing into 1.1 or the search notes, the agent must be
     explicit in its **reasoning** about the abstract's **technical field, the problem it
     solves, its core means or modules, and its main effect or flow**. Where abstract and
     title diverge, **the abstract governs** the summary.
   - **How it appears in the body**: disclosure 1.1 must **not** paste long verbatim stretches
     of the official abstract (that risks plagiarism and blows the word count). **Digest it**
     and compress it **in your own words** into "solution summary + application +
     shortcomings/limitations". The search notes may keep a longer excerpt for your own
     cross-checking, marked as coming from the gazette abstract.
   - **When it is missing**: if an entry has **no** `abstract` or it is empty (an older page
     layout, an unparsed table, and so on), note in the search notes that the entry has no
     abstract field, then complete your understanding from the **detail page**, **Google
     Patents**, or another verifiable source before writing 1.1. **Never** leave it blank with
     a vague reason.

6. **Links and bibliographic data**: take the CNIPA detail URL from the script's output;
   **never invent one**. If the gazette yields only a publication number, add a stable
   **Google Patents** page — `https://patents.google.com/patent/CN…/en` — as a
   **supplementary** public source (still open it to verify).

### B. Google Scholar and Google Patents (**fallback / supplement**)

Use these when **A is unavailable or its results are insufficient**, consistent with prior practice:

1. **Chinese literature and scholarship**: [Google Scholar](https://scholar.google.com) (`scholar.google.com`).
   - Search with **Chinese keywords**, the core terms of the technical solution, and the
     application scenario; 2–3 combined queries are reasonable.
   - To strengthen the Chinese context you can add the Chinese word for "China", `site:.cn`,
     the Chinese word for "patent", or `CN` (kept distinct from a patent number), judged by
     what actually hits.
   - Reach Scholar through **WebSearch** or available browser capability; prefer result links
     that **open and match the title and authors**.
2. **Chinese published patents (supplementary)**: search [Google Patents](https://patents.google.com/)
   by Chinese title, applicant, or publication number (`CN…A` / `CN…B`), using the **stable
   bibliographic page URL** for each entry.
3. **Other sources**: for English literature and non-Chinese patents, keep using Google
   Patents, publisher pages, DOIs, arXiv, and WebSearch.
4. **Keyword construction**: core terms of the technical solution, the application scenario,
   and method names; 2–3 combined queries.

## Analysis requirements

Summarize each **highly relevant** prior patent or publication found:

- Patent number / document identifier
- Key points of the technical solution (**for a CNIPA JSON entry carrying an `abstract`, the
  points must match your understanding of that abstract**; see "`abstract` is mandatory" above)
- Application scenario
- **Limitations**
- **Public source URL (required)**: every entry must carry **at least one publicly reachable
  link consistent with its bibliographic data**, written into the search notes and disclosure
  1.1 so the attorney can re-check it. **Never invent or guess a URL**; open it in a browser
  first and confirm the page loads and matches the same document or patent.

### Link sources and formats (must be accurate)

| Type | Recommended URL form | Notes |
|------|----------------|------|
| US and similar patents (publication number) | `https://patents.google.com/patent/US20240118920A1/en` | Replace `US20240118920A1` with the real publication number; the Google Patents page must open with a matching title and abstract. |
| Chinese patents | **`https://patents.google.com/patent/CNXXXXXXXXXA/en`** (or the corresponding B-type) | **Prefer** the CNIPA gazette or a stable Google Patents bibliographic page; do not rely on a search-session URL that expires. |
| Academic papers (including Scholar) | The Scholar entry page, the publisher's official page, or **`https://doi.org/10.xxxx/...`** | Where a Scholar link redirects or mirrors, use the DOI or publisher page that resolves long-term. |
| arXiv preprints | `https://arxiv.org/abs/2008.09213` | The `abs` page is the canonical entry page; never pass an unverified mirror domain off as official. |
| Journals / conferences | Publisher DOI `https://doi.org/10.xxxx/...` or the official abstract page | The page the DOI resolves to must match the document. |

End with a **search summary** and the **essential differences between this invention and the
prior art**, echoing the end of 1.1 and the shortcomings in 1.2.

## Note-taking habits

To make writing the disclosure easier, keep the patent number, the title, and a one- or
two-sentence solution summary **written after digesting the abstract** (where an
**`abstract`** exists, the summary must be traceable to it). Give the **source URL on its own
line or in a table column for every entry**. Avoid copying long stretches of claims or pasting
whole official abstracts.

### How to write the 1.1 search description (delivered body, mandatory)

The search description at the start of disclosure **1.1** addresses the **attorney and examiner**.
It must **not** expose the agent's search workflow or this skill's tooling.

- **Must include**: the **names of the public databases or channels** actually used (for
  example "the CNIPA China Patent Publication Gazette") and this case's **main search terms** (matching or
  summarizing the Step 5 terms). If some entries had their bibliographic data re-checked on
  **Google Patents** or similar, one clause covering that is enough.
- **Must never appear in the 1.1 body**: script or file names (**`cnipa_epub_search.py`**,
  **`cnipa_epub_crawler.py`**), phrasing such as "the search preferentially used … tooling" or
  "whether the Google Scholar fallback triggered", Playwright, WebSearch, "Agent", the skill's
  repository name, or any other **internal or process metadata**.
- **Example** (replace the search terms and channels with this case's):

  > Search description: searches were run in the **CNIPA China Patent Publication Gazette** and **Google Patents** with search terms such as "batch task scheduling", "heterogeneous cluster scheduling", "task queue reordering", and "load-aware scheduling"; the published text and bibliographic data of some entries were re-checked on the Google Patents pages.

The search notes (internal to the agent, or logged in the conversation) may still record
whether the script ran and whether WebSearch was used as a fallback; **none of that may be
copied into disclosure 1.1**.
