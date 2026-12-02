# Feishu Push Format

> Daily literature digest template delivered to the dedicated Feishu group.
> The `{placeholder}` values are filled by the fine-reading stage.

## Template

```markdown
📅 {YYYY-MM-DD} Literature Daily | Research Field Daily

━━━━━━━━━━━━━━━━━━━━

🏅 #{N} | {Title}
{Journal/Source}, {Year} | {Authors} et al. | {Institution} | ⭐ {score}/10 | Tier: {A-E tier}
DOI: {doi if available} | arXiv: {arxiv_id if available}

💡 One line: {one-line takeaway — why this paper matters or why it is only deferred}

🔬 Method: {experiment/simulation, salt system, temperature, alloy/coating, characterization/electrochemical techniques}

📊 Key results: {specific data or conclusions, with units and test conditions; no vague summaries}

🧭 Commentary: {value to the research mainline, limitations, whether worth full-text reading}

📎 {best available link: DOI / arXiv / PDF / repository}

━━━━━━━━━━━━━━━━━━━━

🏅 #{N+1} | ...
```

Daily pushes should NOT include a fixed "vault linkage" field or forced wiki links; that's low-information. Vault/wiki connections belong in archival notes and later manual wiki integration. If a paper clearly hits a tracked author/network, mention it naturally in the commentary.

## Field Guidelines

| Field | Principle |
|-------|-----------|
| 💡 One line | The reader decides in 15 seconds whether to open the paper. Capture the core contribution; no vague description |
| 🔬 Method | Experiment or simulation? Which salt system? Which characterization (CV/EIS/SEM/XRD/TEM)? Which alloy? |
| 📊 Key results | Concrete data or a definite conclusion. No empty phrasing such as "important findings" or "offers a new perspective" |
| 🧭 Commentary | State the real value to the research mainline, the limitations, and whether it is worth a full read; do not mechanically add a vault link |
| ⭐ Score | The coarse-screen composite score (0-10) for prioritization; the internal six-dimension scoring still uses 0-100 with per-dimension caps validated |

## Example

All papers, identifiers, dates, and numerical results in this example are synthetic.

```markdown
📅 YYYY-MM-DD Literature Daily | Research Field Daily

━━━━━━━━━━━━━━━━━━━━

🏅 #1 | Electrochemical monitoring of impurity X in compound A-B-C system via advanced voltammetry
Electrochimica Acta, 2026 | Zhang, Li, Wang et al. | CAS Institute | ⭐ 9.2/10 | Tier: A_core-mainline
DOI: <DOI> | arXiv: <ARXIV_ID>

💡 One line: First application of method X to system Y for impurity quantification; detection limit improved ~5x over prior art.

🔬 Method: 500°C MgCl₂-KCl-NaCl; Pt working electrode, Ag/AgCl reference; Ar at varying H₂O partial pressure; SWV quantification of MgOHCl, cross-validated by titration.

📊 Key results:
  · SWV detection limit 8 ppm O (vs. prior-art CV method ~39 ppm)
  · Peak current linear in MgOHCl concentration, R²=0.997 (0-200 ppm range)
  · Peak position drift <5 mV over a 200 h stability test

🧭 Commentary: Tier A candidate. Its value is pushing impurity-monitoring sensitivity from CV to SWV, feeding the monitor-control-verify loop directly; the full text is needed to check reference-electrode stability and the calibration method.

📎 https://example.org/paper

━━━━━━━━━━━━━━━━━━━━

🏅 #2 | ...
```

## Delivery

```python
send_message(
    target="feishu:<chat_id>",
    message="<formatted_digest>"
)
```

Use `send_message(action='list')` to discover the chat_id if unknown. The target must be a group the Hermes bot has been added to as a member (Feishu group settings → bots → add).
