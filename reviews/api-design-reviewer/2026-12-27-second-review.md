# Second review: `api-design-reviewer`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `api-design-reviewer`
- **risk_class_declared:** B | **risk_class_recommended:** B (agree — local stdlib-only Python scripts, no network)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (440), `source.json` (72), `references/api_antipatterns.md` (680), `references/rest_design_rules.md` (487), `scripts/api_linter.py` (965), `scripts/api_scorecard.py` (1670), `scripts/breaking_change_detector.py` (1111)
- **blockers:**
  1. `scripts/api_scorecard.py` (1,670 lines) (`SAFETY.md` §6 `R10`) — exceeds the 1,500-line single-code-file limit (total Python code is 3,746 lines across 3 files, under 5,000). **Fix:** split `api_scorecard.py` into modules each ≤1,500 lines, or obtain and document an explicit maintainer `R10` exception with 3 reviewers.
- **notes:**
  - Code security across all 3 scripts is clean (stdlib-only, no network, no subprocess, no `eval`/`exec`, no credential access).
  - `SKILL.md:20,23,26` passes `-o`, but all three scripts accept only `--output` (functional mismatch).
  - `SKILL.md:399` hardcodes `engineering/skills/api-design-reviewer/scripts/api_linter.py` in a pre-commit example.
  - All 3 scripts open input/output files without `encoding="utf-8"`.
  - `scripts/api_scorecard.py:25` has unused `import math`.
  - `references/rest_design_rules.md:351` shows benign doc example `Basic dXNlcjpwYXNzd29yZA==` (`user:password`).
  - `source.json:4` description is truncated with `...`.
- **summary:** Clean local OpenAPI linter, breaking-change detector, and scorecard with zero security flaws, but blocked by `R10` because `api_scorecard.py` is 1,670 lines (over the 1,500-line single-file limit).
