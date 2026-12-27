# Second review: `incident-commander`

- Reviewer: independent AI second review (`research` subagent, Chunk 5, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `incident-commander`
- **risk_class_declared / recommended:** `B` / `B`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `README.md` (252), `SKILL.md` (480), `source.json` (72), `assets/incident_report_template.md` (171), `assets/runbook_template.md` (289), `assets/sample_incident_classification.json` (14), `assets/sample_incident_data.json` (276), `assets/sample_incident_pir_data.json` (74), `assets/sample_timeline_events.json` (263), `assets/simple_incident.json` (6), `assets/simple_timeline_events.json` (30), `expected_outputs/incident_classification_text_output.txt` (44), `expected_outputs/pir_markdown_output.md` (88), `expected_outputs/simple_incident_classification.txt` (44), `expected_outputs/timeline_reconstruction_text_output.txt` (110), `references/communication_templates.md` (591), `references/incident-response-framework.md` (372), `references/incident_severity_matrix.md` (292), `references/rca_frameworks_guide.md` (562), `references/reference-information.md` (201), `references/sla-management-guide.md` (566), `scripts/incident_classifier.py` (914), `scripts/pir_generator.py` (1638), `scripts/timeline_reconstructor.py` (1007)
- **blockers:**
  - `scripts/pir_generator.py:1-1638` — **R10**: Single code file is 1,638 lines (>1,500-line limit; total code 3,559 lines, under 5,000). **Fix:** Split `pir_generator.py` into smaller modules (e.g., templates/data + RCA logic + CLI) so every file is ≤1,500 lines, OR record a maintainer R10 exception with a 3rd independent reviewer (`SAFETY.md` §6 R10).
- **notes:** All 3 Python scripts are pure stdlib with no network, credentials, subprocess, or `eval`/`exec`. Minor bugs/nits: `README.md:185` and `SKILL.md:388` pass `--timeline timeline.md` to `pir_generator.py` (expects JSON); `README.md:201` shows a placeholder `curl -s "monitoring-api/events"` snippet; `SKILL.md:163` describes human IC emergency spend authority (not an agent action).
- **summary:** Clean, offline stdlib incident-management toolkit with zero dangerous code patterns, blocked solely by `scripts/pir_generator.py` exceeding the R10 1,500-line single-file limit.
