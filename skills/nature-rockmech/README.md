# `nature-rockmech` Skill

> **The `nature-` prefix is this repository's namespace, not the journal.** This
> skill serves English-language engineering journals in rock mechanics and mining
> (IJRMMS, RMRE, TUST, IJMST, JRMGE) and is **not for Nature-portfolio targets** —
> the stance conflicts; use `nature-polishing` for those.

`nature-rockmech` is an overlay for `nature-skills` that adapts general
Nature-leaning writing discipline to **rock mechanics / mining engineering**
submissions to English-language engineering journals: IJRMMS, RMRE, TUST,
IJMST, JRMGE.

It is not a model. There are no weights and nothing is fine-tuned. The
adaptation is: add axis values, write fragments, wire them into the manifest.
Everything is Markdown.

## What it is for

- Diagnosing why a rock-mechanics manuscript reads like a Nature paper and gets
  rejected by an engineering journal
- Checking that experimental papers report the eight specimen-condition items
  reviewers always ask for
- Checking that numerical papers keep the calibration set separate from the
  validation set
- Enforcing a domain terminology and symbol baseline (`rockburst` spelling,
  `UCS` versus `peak strength`, the four conflicting meanings of `σc`,
  `confining pressure` versus `lateral pressure`, AE acquisition parameters)
- Supplying the evidence chain that borehole-pressure-relief and rockburst
  papers are expected to present

## What it does not do

- Nature / Science portfolio targets. The stance conflicts: `for the first time`
  and `we reveal` framing is normal there and measurably absent from all 35
  engineering-journal samples behind this layer.
- Section-level moves and sentence-level English. Those stay in
  `nature-polishing` and are inherited, not copied.

## Layout

```
nature-rockmech/
├── SKILL.md                     # router
├── manifest.yaml                # two axes: paper_type, journal
├── README.md
├── agents/openai.yaml
├── static/
│   ├── core/
│   │   ├── failure-modes-rockmech.md    # 8 failure modes + 3 red lines
│   │   └── output-format.md             # 5-step output, evidence-ID discipline
│   └── fragments/
│       ├── paper_type/{experimental,numerical,mixed,review,research}.md
│       └── journal/{elsevier-rockmech,ijrmms,rmre,ijmst}.md
└── references/
    ├── terminology-baseline.md          # measured, per-journal evidence
    ├── topic-borehole-relief-rockburst.md
    ├── nature-tier-contrast.md          # not loaded by default
    └── evidence-matrix.md               # 36-slot table, rule provenance
```

## Install

This directory must sit under the upstream clone's `skills/`:

```
nature-skills/
└── skills/
    ├── nature-shared/          # untouched; shared discipline layer
    ├── nature-polishing/       # untouched; section + language rules
    └── nature-rockmech/        # this directory — the only place you maintain
```

Manifest paths such as `../nature-shared/core/ethics.md` are relative; they
resolve only from inside `skills/`. Placed anywhere else, every shared-layer
path breaks.

Requires the repository-relative files `SKILL.md`, `README.md`, `manifest.yaml`,
plus `agents/openai.yaml` for implicit invocation metadata — the same set the
upstream validators enforce:

```
python scripts/validate-skill-metadata.py
python scripts/validate-repository.py
```

Both pass with this directory in place. See
[Syncing upstream updates and checking paths](#syncing-upstream-updates-and-checking-paths)
for the path-check procedure after every upstream pull.

## Getting upstream

This machine has no git. Two ways:

**Method A (recommended, requires git)**

```
git clone https://github.com/CamiloMartinezM/nature-skills.git
cd nature-skills
git log -1 --format=%H        # record the commit SHA to pin the version
```

**Method B (without git)**

Download `https://codeload.github.com/CamiloMartinezM/nature-skills/zip/refs/heads/main`,
unzip it, and rename `nature-skills-main/` to `nature-skills/`.

Then copy this directory in its entirety into `nature-skills/skills/nature-rockmech/`.

## Boundary with upstream

| Allowed | Not allowed |
|---|---|
| Add or edit anything in this directory | Edit anything under `nature-shared/` |
| Reference `../nature-shared/` by relative path | Put domain content into the shared layer (pollutes upstream and conflicts on `git pull`) |
| Override `paper_type` and `journal` | Override `section` and `language` (inherited from `nature-polishing`) |

Upstream iterates fast (`nature-polishing` has already reached v6.6.0). Editing
its files produces Markdown merge conflicts on `git pull` that are the hardest
kind to resolve. That is the only reason this layer exists.

## Syncing upstream updates and checking paths

```
cd nature-skills
git pull
# If upstream's manifest.yaml structure changes (new axis, new condition-field syntax),
# check by hand whether this directory's manifest.yaml must follow
git log -1 --format=%H    # update the recorded commit SHA
```

Conditions that trigger a manual check: upstream renamed a file in `always_load`,
changed the syntax of the `condition` field in `references.on_demand`, or added
an axis. A mere update to fragment content needs no action.

### Required at first install: path check

The 7 paths in `manifest.yaml` that point to `../nature-shared/` are **assumptions
about upstream's structure**. After the first placement into the clone they must
be checked:

```powershell
cd nature-skills\skills\nature-rockmech
$paths = Select-String -Path manifest.yaml -Pattern '\.\./nature-shared/[^ ]+' -AllMatches |
         ForEach-Object { $_.Matches.Value } | Sort-Object -Unique
foreach ($p in $paths) {
  $f = Resolve-Path $p -ErrorAction SilentlyContinue
  if ($f) { "OK   $p" } else { "MISS $p" }
}
```

- All `OK` → the shared-layer references are valid; proceed to acceptance.
- Any `MISS` → upstream's structure does not match the assumption. In that case
  **do not edit this layer's files to adapt**; first confirm upstream's real
  structure (`git ls-tree -r HEAD --name-only | Select-String 'shared|manifest'`),
  then decide whether to change the path or drop that entry.

This layer has a degradation design: when `always_load_shared` and the three
shared `on_demand` entries are missing they are **skipped rather than raising an
error**, and the two files in `static/core/` carry equivalent constraints as a
fallback. So an unavailable shared layer does not stop this layer from working;
it only affects consistency with upstream.

### Structure verification record (2026-11-30)

Upstream was placed with **git clone** at `D:\AI storge\skill-making\nature-skills\`:

```
commit  efcd39d975ef7db817c9513e91ea83f6556739eb
date    2026-11-28 02:24:26 +0000
msg     chore: update star history
clone   --depth 1 (shallow, no history; when history is needed run git fetch --unshallow)
```

> On this machine a direct connection to `github.com:443` does not work; the
> system proxy is at `127.0.0.1:7900`. It has been set as local configuration
> inside that repository:
> `git config http.proxy http://127.0.0.1:7900`. Reset it when changing machines
> or proxy ports.

Structure measured after unpacking:

```
skills/                 25 skill directories (including nature-shared, nature-polishing, nature-rockmech)
  nature-shared/core/    reader-workflow / paper-type-taxonomy / ethics / terminology-ledger
                         / consistency-sweep / main-text-discipline / discussion-argument-language ...
  nature-polishing/      SKILL.md + manifest.yaml v6.6.0 + static/ + references/ + agents/
scripts/                 validate-skill-metadata.py / validate-repository.py / validate-readmes.py ...
```

**The architecture described in the handover notes holds**: the `skills/` wrapper
directory, the `nature-shared/` shared layer, and router + manifest + axes are
all present.

One lesson: at the time, the package index at `data.jsdelivr.com` returned only
42 files and 6 top-level entries (missing `skills/` and `nature-shared`), while
the actual repository is 35.9 MB. **A third-party index cannot be used as the
basis for the structure**; go by the clone result.

A file-by-file comparison of the zip snapshot with the git clone showed only
line-ending differences (CRLF vs LF) and identical content, which shows that the
version previously installed from the zip was not distorted.

All three upstream validations passed:

```
python scripts/validate-skill-metadata.py   → 25 skill directories, 24 triggerable skills
python scripts/validate-repository.py       → 25 skill directories checked
python scripts/validate-readmes.py          → README validation passed
```

### Current git working-tree status

```
 M README.md                ← badge 23→24
 M README_EN.md             ← badge 23→24
?? skills/nature-rockmech/  ← this overlay (untracked)
```

**Not yet committed.** Whether to commit, how to word the commit message, and
whether to fork and open a PR against upstream are up to you; just say so when
needed.

To add this skill, two places in upstream were modified (**these are the only
upstream changes; they will conflict on `git pull` and must be replayed**):

1. The skills badge in `README.md` / `README_EN.md`: 23 → 24
2. One `nature-rockmech` row added to the skill index table in each of the two
   READMEs

The upstream validators enforce these two items; without them the checks go red.
To replay: after `git pull`, rerun `python scripts/validate-repository.py` and
add the badge and index rows as the errors direct.

### Self-check after installation

```powershell
cd nature-skills\skills\nature-rockmech
$paths = Select-String -Path manifest.yaml -Pattern '(\.\./nature-shared/|static/|references/)[^ ]+' -AllMatches |
         ForEach-Object { $_.Matches.Value } | Sort-Object -Unique
foreach ($p in $paths) { if (Test-Path $p) { "OK   $p" } else { "MISS $p" } }
```

All `OK` is expected. The 7 entries under `../nature-shared/` are cross-directory
references and are also the only targets upstream allows to leave the skill
directory (this rule is hard-coded in `check_manifest_path`:
`referenced path may only leave the skill directory for ../nature-shared/`).

## Provenance

Every technical rule in the fragments carries an evidence ID (`[E23]`), resolved
in `references/evidence-matrix.md` — 36 slots, 35 full-text PDFs extracted and
read. Rules with no sample behind them are marked `[Inferred]`; the one gap that
matters is marked `[Sample pending]`.

The evidence base itself (36 PDFs + 10 contrast papers) lives in `refs/` next to
`skills/` and is not part of the skill. The full-text extraction copies are in
`_work/txt/` (outside the skill; they belong to the working directory).

Workflow for changing a rule:

1. add the evidence to `evidence-matrix.md`
2. change the fragment
3. update the IDs in the fragment

Doing it in the other order — write the rule, then hunt for support — makes the
IDs decorative and the layer degrades into another impression-driven prompt.

## Status: Beta

**Target venues: English-language engineering journals.** All four `journal`
values are English titles; language work uses the `en` language fragment
inherited from `nature-polishing`.

Beta, not Stable. 35 engineering-journal papers plus 10 Nature Portfolio papers
are extracted, all twelve writing dimensions have at least three independent
supports, and every slot plus N01–N10 carries citations — but:

**The key finding (2026-11-30, after the third batch of samples): Nature Portfolio
is not one house style, it is four tiers.**

| Tier | Samples | Main figures | Extended Data | `we`/1k words | `here we` | Abstract |
|---|---|---|---|---|---|---|
| Flagship / Nat Geosci | N01–N03 | 5–6 | 7–8 | 7.1–7.5 | yes | phenomenon → gap → `Here we` |
| Nature Communications | N10 | 6 | 0 | 4.4 | yes | same, plus Code availability |
| Communications series | N04 | 7 | 0 | 2.2 | yes | same, plus numbers |
| Scientific Reports | N05–N09 | 12–24 | 0 | 0.0–0.3 | **no** | engineering-journal style |

Open items:

- the rules have not been validated on a real submission (upstream defines Stable
  as "validated on real academic content");
- all five Scientific Reports samples come from one journal; npj and
  Communications Earth & Environment remain unmeasured;
- the flagship journals still have no pressure-relief sample (N10 is Nature
  Communications on fault mechanics);
- mesh independence is reported by 3 of 35 engineering samples and 0 of 10 Nature
  samples, so it stays a recommendation, not a rule;
- damping samples still only report local damping (E12, N06); none gives
  Rayleigh parameters.

Closed on 2026-11-30: missing Nature-family contrast (N01–N04), missing
pressure-relief sample (N05, N07), missing numerical-led sample (N06, N10),
missing high-tier numerical sample (N10, Nature Communications), missing
rockburst-numerical sample (N08, N09). One inherited rule was **falsified**:
Nature-family writing does *not* use `for the first time` (0 hits in all ten,
0 in all 35 engineering papers). The real tier markers are first-person density,
whether `here we` appears, and the ratio of main figures to Extended Data. See
`references/evidence-matrix.md` Section 6.

Closing the remaining gaps requires 2–3 more SciRep-tier papers (other Nature
Portfolio sub-journals) plus one round of real submission.

## Acceptance test

First run this layer's built-in check (three assertions: every path in the
manifest exists, every `[E##]` can be found in the evidence matrix, and the
`name` in SKILL.md matches the one in the manifest):

```
cd nature-skills\skills\nature-rockmech
python tests\test_manifest_paths.py
# paths checked: 20 / evidence IDs: 36 in matrix, 35 cited / PASS
```

Currently the only ID known not to be cited by any fragment is E31 — it has no
PDF and is used only to record the gap in the evidence matrix.

Then run the three upstream validations; all should be green:

```
cd ..\..
python scripts\validate-skill-metadata.py
python scripts\validate-repository.py
python scripts\validate-readmes.py
```

Finally, run a real passage through it (preferably one from your own manuscript)
and check three things:

1. Which fragments actually loaded? (against the manifest's two axes)
2. Did the output follow the five steps in `static/core/output-format.md`?
3. Does every judgement carry an ID, and does that ID resolve in
   `evidence-matrix.md`?

All three, or it is not installed correctly.
