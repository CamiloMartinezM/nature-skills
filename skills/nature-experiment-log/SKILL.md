---
name: nature-experiment-log
description: "Standardized experiment logging — upload or read local images, audio, and text directly and produce Markdown with YAML frontmatter; optional Feishu CLI and Obsidian integration."
license: MIT
metadata:
  author: Jiahao8595
  hermes:
    tags: [research, experiment, logging, feishu, obsidian, automation]
    related_skills: [nature-literature-pipeline, feishu-cli-integration, obsidian]
---

# experiment-log — Standardized Experiment Logging

## Input methods

Load automatically when the user submits raw experiment material in any of these ways:

- **Direct upload** — images, audio, voice transcripts, or text submitted in the current session.
- **Local material** — a local file or folder path for the agent to read and organize.
- **Feishu group** — group messages and attachments read through the optional `feishu-cli-integration`.

## Output methods

- **Local Markdown** — save the log and its raw attachments into a plain local folder chosen by the user; when no directory is given, return save-ready Markdown first rather than picking a path unilaterally.
- **Obsidian vault** — write into a vault through the optional `obsidian` skill, using the bundled templates for the index, anomaly log, and equipment tracking.

The core flow does not require Feishu or Obsidian. Feishu group input is the only case that needs a bot already joined to the target group with the `im:message`, `im:message.group_msg`, and `im:resource` permissions.

## Processing flow

1. Receive uploaded material, read local files, or fetch material from a configured Feishu group.
2. Extract structured information through vision_analyze and text parsing.
3. Confirm missing or ambiguous fields with the user; never guess experimental conditions or results.
4. Confirm the output method and target directory, then generate the experiment ID and sample batch ID.
5. Write `{OUTPUT_ROOT}/Experiment-Logs/{system}/{type}/{exp_id}.md`.
6. Archive raw attachments to `{OUTPUT_ROOT}/raw/experiments/YYYY.MM.DD_description_EXPID/` and reference them from the log.
7. If the index template is in use, update the experiment index; append an entry to the anomaly log whenever an anomaly is found.
8. Tell the user exactly where the generated file and the raw material ended up.

Ask about ambiguous information (a temperature the user cannot recall, an unclear sample number) rather than guessing a value into the log.

## Directory structure

```
/vault/
├── raw/experiments/                       ← raw layer (archive)
│   └── YYYY.MM.DD_description_EXPID/
│       ├── notes.md
│       ├── images/
│       └── audio/
│
wiki/Experiment-Logs/                       ← standard layer (output)
├── Experiment-Index.md
├── Anomaly-Log.md
├── {System A}/
│   ├── Experiment-Type-1/
│   ├── Experiment-Type-2/
│   └── ...
├── {System B}/
│   └── ...
└── Common/
    └── Equipment-And-Reagent-Tracking.md
```

## Experiment ID rules

```
{system code}-{equipment code}-YYMMDD-{sequence}
  │        │       │       └─ sequence within the day (from 001)
  │        │       └─ date
  │        └─ equipment code (M=muffle furnace, T=tube furnace, E=electrochemistry,
  │           G=glovebox, F=controlled-atmosphere furnace, B=general)
  └─ system code (your own convention, e.g. CL / NO / OX / HY)
```

## Sample batch ID rules

```
{system code}-{candidate number}-B{sequence}
  │        │         └─ salt-preparation batch number
  │        └─ candidate formulation number
  └─ system code
```

Keep `sample_batch` identical when one batch of samples spans several experiments, so dataview can track it.

## Equipment codes

| Code | Equipment | Use |
|------|------|------|
| M | Muffle furnace | Heat treatment, immersion corrosion |
| T | Tube furnace | Atmosphere control, dehydration, thermal stability |
| E | Electrochemical workstation | CV/SWV/EIS |
| G | Glovebox | Salt preparation, weighing, sampling |
| F | Controlled-atmosphere furnace | Precise atmosphere control |
| B | General | Drying, cleaning, sample preparation |

Extend to match the equipment actually in use.

## Optional Obsidian integration

This skill can output Markdown into a plain local folder, or work alongside an [Obsidian](https://obsidian.md) vault. Obsidian is a note system built on local Markdown files; combined with the [Dataview](https://github.com/blacksmithgu/obsidian-dataview) plugin it supports dynamic queries and dashboards over experiment data.

**Why Obsidian:**
- Every log is plain-text Markdown, so it is version-controllable and fully searchable
- The YAML frontmatter structure lets dataview generate experiment lists, anomaly summaries, and equipment-usage records automatically
- Local storage, no cloud dependency, data stays with you

**After installing the skill, create these files in the vault:**

| File | Template | Purpose |
|------|------|------|
| `Experiment-Logs/Experiment-Index.md` | `templates/experiment-index.md` | Dataview query dashboard |
| `Experiment-Logs/Anomaly-Log.md` | `templates/anomaly-log.md` | Anomaly records |
| `Experiment-Logs/Common/Equipment-And-Reagent-Tracking.md` | `templates/equipment-tracking.md` | Equipment and reagent tracking |

Copy the template files to the matching locations in your Obsidian vault to use them.

## Reference examples

The `references/` directory contains three complete experiment-log examples covering common experiment types:

| File | Experiment type |
|------|---------|
| `references/example-log.md` | Materials immersion corrosion experiment |
| `references/example-electrochemical.md` | Electrochemical characterization (CV window test) |
| `references/example-thermal-stability.md` | Thermal stability experiment |

Each example contains complete YAML frontmatter and a Markdown body, and can be modified directly as a template.

## Optional Feishu CLI integration

Use the `feishu-cli-integration` skill when material has to come from a Feishu group:

- Pull messages: `lark-cli im +chat-messages-list --chat-id oc_*** --page-size 30 --sort asc`
- Download images: `lark-cli im +messages-resources-download --message-id *** --file-key *** --type image --output <relative path>`
- ⚠️ `--output` accepts relative paths only, so `cd` into the `raw/experiments/` archive directory first

Get the group ID and bot permissions from the `feishu-cli-integration` skill's configuration.

## Customization guide

- **System codes**: define them for your own experimental systems (CL/NO/OR/PO and so on)
- **Experiment types**: create subdirectories under `wiki/Experiment-Logs/{system}/` as needed
- **YAML fields**: the template is a suggested structure; add or remove fields freely
- **Equipment codes**: extend to match the lab's actual equipment
- **Output root**: either a plain local folder or an Obsidian vault root

## Related files

| File | Purpose |
|------|------|
| `references/example-log.md` | Complete experiment-log example |
| `wiki/Experiment-Logs/Experiment-Index.md` | Dataview dashboard |
| `wiki/Experiment-Logs/Anomaly-Log.md` | Anomaly-log format |
| `wiki/Experiment-Logs/Common/Equipment-And-Reagent-Tracking.md` | Equipment and reagent tracking |
