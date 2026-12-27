# Second review: `simpy`

- Reviewer: independent AI second review (`research` subagent, Chunk 8, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `simpy`
- **risk_class_declared / risk_class_recommended:** `B` / `B`
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `CHANGES.md` (17 lines), `LICENSE.md` (21 lines), `SKILL.md` (300 lines), `source.json` (75 lines), `references/cli-guide.md` (291 lines), `references/events.md` (231 lines), `references/monitoring.md` (268 lines), `references/process-interaction.md` (269 lines), `references/real-time.md` (180 lines), `references/resources.md` (277 lines), `references/simulation-methodology.md` (296 lines), `references/sources.md` (201 lines), `scripts/_common.py` (478 lines), `scripts/basic_simulation_template.py` (440 lines), `scripts/bounded_queue_scenario.py` (126 lines), `scripts/event_trace_summary.py` (300 lines), `scripts/replication_runner.py` (197 lines), `scripts/resource_monitor.py` (489 lines), `scripts/validate_simulation_config.py` (111 lines)
- **blockers:** none
- **notes:** Code totals 2,141 lines across 7 Python files (max 489 lines, well within `R10`). Exemplary defensive design: runtime-enforced `simpy==4.1.2` pin, URL/symlink/non-regular/oversize/duplicate-key/`NaN`/unknown-key rejection, hard time/event/entity/replication/trace caps, atomic `0o600` writes, zero network/subprocess/eval/exec. Minor notes: `scripts/_common.py:83` checks leaf `is_symlink()` but not parent directories; `SKILL.md:286` dev test command uses unpinned `--with pytest` and references unbundled `tests/simpy`; `source.json:50` lists `executes_code: ["python"]` (setup also uses `uv`); `source.json` omits `review.reviewers`.
- **summary:** Exemplary Class B simulation skill with thoroughly hardened, bounded, zero-network stdlib+SimPy helpers and pinned dependency enforcement.
