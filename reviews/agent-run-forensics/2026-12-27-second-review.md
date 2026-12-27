# Second review: `agent-run-forensics`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `agent-run-forensics`
- **risk_class_declared:** B | **risk_class_recommended:** B (agree — local read-only stdlib Python CLIs, no network)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (81), `source.json` (72), `assets/claims_example.txt` (7), `assets/forensic_answer_template.md` (17), `references/claim_verification.md` (62), `references/recorded_vs_inferred.md` (63), `references/trace_sources.md` (61), `scripts/claim_checker.py` (224), `scripts/trace_core.py` (821), `scripts/trace_finder.py` (164), `scripts/trace_timeline.py` (293)
- **blockers:**
  1. `source.json:49` (`SAFETY.md` §5) — `capabilities.filesystem.read: "working-folder"` under-declares reads outside the working folder. `scripts/trace_core.py:646-663,705-724`, `scripts/trace_finder.py:11-12,53-54`, and `references/trace_sources.md:10-16` read `~/.claude/projects`, `~/.codex/sessions`, and `~/.codex/archived_sessions` (relocatable via `CLAUDE_CONFIG_DIR` / `CODEX_HOME`, or arbitrary `--trace PATH`). **Fix:** declare `filesystem.read: ["working-folder", "~/.claude/projects", "~/.codex/sessions", "~/.codex/archived_sessions"]` and note `CLAUDE_CONFIG_DIR`/`CODEX_HOME`.
- **notes:**
  - `source.json:50` (`filesystem.write: "working-folder"`) is slightly over-declared (scripts only write to `tempfile.TemporaryDirectory()` during `--sample`).
  - `SKILL.md:72-73` references unbundled `hooks/forensics_hint.py` from the parent plugin.
  - `scripts/trace_core.py:269,775` contain `# noqa: SEC-AUDITOR` comments (benign scanner explanations, not `R5` steering); line 777 holds fake fixture key `sk-ant-api03-FAKEFAKEFAKEFAKEFAKE00` to exercise redaction.
  - Redaction (`trace_core.py:41-73`) is comprehensive and always-on with no disable flag.
  - Consider adding a brief indirect-injection warning in `SKILL.md` since parsed transcripts contain untrusted tool outputs.
  - `source.json:4` description is truncated with `...`. Code size: 1,502 lines total across 4 files (max single file 821 lines) — passes `R10`.
- **summary:** Well-engineered, read-only transcript forensics tool with strong always-on secret redaction; blocked solely on under-declared `filesystem.read` paths outside the working folder.
