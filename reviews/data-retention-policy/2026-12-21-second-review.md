# Second review: `data-retention-policy`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 77 | yes |
| `scripts/retention_schedule.py` | 102 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 72 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/data-retention-policy/2026-12-19-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/data-retention-policy` (0 hard failures; 0 hits; domain `github.com` from the notice only).

- Risk class: B (agree — one bundled stdlib-only Python script, no network, no writes)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 Mohit Aggarwal); commit `37d4b5ba…` pinned; modified per `CHANGES.md` (author's "Run this skill in your browser" promo line removed; no `mohitagw15856.github.io` link remains); content hash matches current folder.
  - Code review (`scripts/retention_schedule.py`): stdlib only (`argparse`, `json`, `sys`, `datetime`); reads one JSON file or stdin; no subprocess/eval/exec; no network; no file writes; loops are over the input list only. `add_months` (lines 36–43) is correct including leap-year February and month-end clamping; `load` rejects non-lists; bad JSON / bad dates raise and are caught in `main` with exit 1 and no sensitive data in errors. Empty list → `completeness 0.0` without division by zero (line 70). Output uses two 🔴 emoji (lines 96, 98) — cosmetic.
  - Instructions: no override/hide/skip text, no reviewer-directed text, no fetch-and-obey, no hidden/encoded content.
  - **R23 (regulated field — `legal/privacy`, `legal/compliance`):** passes, but narrowly. The only professional-referral instruction is anti-pattern line 66: "Do not present statutory periods as advice — flag where legal/compliance must confirm the minimums." That does tell the agent not to present the output as legal advice and to flag that legal/compliance must confirm; it satisfies R23 as written. Recommended (non-blocking) improvement: make it explicit in the output instructions — e.g. end every schedule with a line telling the user this is general information, not legal advice, and that a qualified privacy lawyer/compliance professional should review the periods before adoption. As it stands the instruction lives only in the Anti-Patterns checklist and a model could under-weight it.
  - No R24 promotion. `filesystem.write: none` matches the script.
