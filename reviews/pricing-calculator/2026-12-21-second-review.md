# Second review: `pricing-calculator`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 81 | yes |
| `scripts/pricing.py` | 102 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 72 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/pricing-calculator/2026-12-18-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/pricing-calculator` (0 hard failures; 0 hits; domain `github.com` from the notice only).

- Risk class: B (agree — one bundled stdlib-only Python script, no network)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 Mohit Aggarwal); commit `37d4b5ba…` pinned; modified per `CHANGES.md` (author's promo line removed; no `mohitagw15856.github.io` link remains); content hash matches current folder.
  - Code review (`scripts/pricing.py`): stdlib only (`argparse`, `json`, `sys`); reads one JSON file or stdin; no subprocess/eval/exec; no network; no file writes; no unbounded loops. `current_price <= 0` raises (line 39–40); break-even division only when `contrib > 0` (line 46); `be_vol_drop` is guarded for `new_contrib > 0` (line 61). Edge case: `current_volume: 0` divides by `vol` in that expression and raises ZeroDivisionError, which `main` catches (line 80) and exits 1 with "division by zero" on stderr — fails safely, no wrong number printed. Math: margin = (price − cost)/price; break-even units = fixed/contribution; break-even volume drop = 1 − today_profit/(new_contrib × vol), which is algebraically correct. Errors go to stderr, exit 1.
  - **Declaration mismatch (cosmetic):** `capabilities.filesystem.write` is `"working-folder"` but the script writes nothing; should be `"none"`.
  - **Dangling cross-folder reference:** line 14 links `../pricing-strategy/SKILL.md` and line 68 says "pair with pricing-strategy". `skills/pricing-strategy` does exist in this repository, so the relative link resolves here, but it points outside the skill's own folder and breaks in any single-skill download — the `CHANGES.md` claim of "removed promotional or dangling external references" is not fully accurate. Recommend turning it into plain text ("pair with the pricing-strategy skill, if installed").
  - Instructions: no override/hide/skip text, no reviewer-directed text, no fetch-and-obey, no hidden/encoded content. Not a regulated market (`business/strategy`, `business/small-business`), so R23 does not apply; the output is a numbers model with assumptions stated, not financial advice. No R24 promotion.
  - Cosmetic: script prints 🟢/🔴 emoji arrows (line 94).
