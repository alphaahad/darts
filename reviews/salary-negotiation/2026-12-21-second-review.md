# Second review: `salary-negotiation`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 76 | yes |
| `scripts/comp_compare.py` | 90 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 72 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/salary-negotiation/2026-12-18-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/salary-negotiation` (0 hard failures; 0 hits).

- Risk class: B (agree — one bundled stdlib-only Python script, no network, no writes)
- Verdict: APPROVE
- Blockers: none
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 Mohit Aggarwal); commit `37d4b5ba…` pinned; modified per `CHANGES.md`; content hash matches current folder.
  - Code review (`scripts/comp_compare.py`): stdlib only (`argparse`, `json`, `sys`); reads one JSON file path or stdin; no subprocess/eval/exec/import of untrusted code; no network; no file writes; no unbounded loops. Division by zero is guarded for `equity_years == 0` and `signing_years == 0` (lines 49–50); bad JSON or bad shapes raise and are caught in `main` with a message to stderr and exit 1 — fails safely, no sensitive data in errors. Math: `total = base + bonus + equity_total/equity_years + signing/signing_years` is correct.
  - Instructions: no override/hide/skip text, no reviewer-directed text, no fetch-and-obey, no hidden/encoded content. Script command is local and named; only reads a working-folder JSON file, matching `filesystem.read: working-folder`, `write: none`.
  - Regulated-field rule: primary category `people/compensation`, also `everyday/career` — neither finance, legal nor health, so R23 does not apply. The content is negotiation preparation, not presented as financial advice.
  - No R24 promotion (the upstream "run in browser" promo line was removed; no `mohitagw15856.github.io` link remains in the file).
  - Cosmetic: the notice on line 6 ("removed promotional or dangling external references") is vaguer than the `CHANGES.md` row (only the promo line was removed) — harmless.
