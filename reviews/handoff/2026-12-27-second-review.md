# Second review: `handoff`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `handoff`
- **risk_class_declared:** B | **risk_class_recommended:** B
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (72), `LICENSE` (21, MIT), `SKILL.md` (53), `references/companion_tooling.md` (56), `references/deduplication_discipline.md` (196), `references/handoff_structure.md` (163), `references/next_session_skill_matching.md` (121), `scripts/artifact_deduplicator.py` (244), `scripts/handoff_template_generator.py` (217), `scripts/skill_recommender.py` (185)
- **blockers:**
  - `source.json:50` vs `SKILL.md:18` & `scripts/handoff_template_generator.py:193,199` (`SAFETY.md` §5): `filesystem.write` declares `"working-folder"`, whereas `mktemp -t handoff-XXXXXX.md` / `--mktemp` write to the system temp directory (`tempfile.mkstemp`) and `--out` writes to any caller-supplied path. Fix: update `filesystem.write` to include system temp dir (or restrict output to working folder).
  - `source.json:25-31` vs `SKILL.md:7-9,16` (`CREDITS.md` §5, §12): `SKILL.md` explicitly credits upstream derivation from Matt Pocock (`@mattpocock`, MIT), but `source.json` `authors` lists only `alirezarezvani`. Fix: add Matt Pocock with `"role": "original-author"`.
- **notes:** All 3 Python scripts are pure stdlib-only (646 total lines, well within `R10`), with no network, subprocess, eval/exec, or credential reads. `references/companion_tooling.md:28,32` mentions `../agents/cs-handoff-author.md` and `../commands/cs-handoff.md` (dangling upstream wrapper notes). `scripts/handoff_template_generator.py:198-201` lacks `OSError` handling for `--out`. `scripts/skill_recommender.py` recommends upstream repo skill names that may not be installed locally.
- **summary:** Clean local stdlib-only Class B skill; needs accurate `filesystem.write` declaration and `original-author` credit for Matt Pocock in `source.json`.
