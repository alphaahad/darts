# Second review: `stock-snapshot`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 66 | yes |
| `CHANGES.md` | 13 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 70 | yes |

- Risk class: C (agree with `source.json`; keyless network `curl` to `query1.finance.yahoo.com`)
- Verdict: REQUEST CHANGES
- Blockers:
  1. `capabilities.executes_code` is `false`, but the skill's core step tells the agent to run `curl -s -A "Mozilla/5.0" "https://query1.finance.yahoo.com/v8/finance/chart/..."` (and presents it as rerunnable). This is undeclared execution observed in review (SAFETY §5); the sibling `package-health` skill correctly declares `["curl"]`. Set `executes_code` to include `curl`.
- Notes:
  - Provenance: MIT, pinned commit `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, author Mohit Aggarwal; `LICENSE` matches. Modification notice at top and `CHANGES.md` accurately record the three changes (R23 adviser sentence, promo removal, dangling link replaced).
  - R23 (regulated finance market): satisfied — the skill has a firm no-advice fence and explicitly tells the agent to say a licensed financial adviser should be consulted for real investment decisions. Output carries the not-advice caveat.
  - Read-only, no credentials, only `query1.finance.yahoo.com` contacted over HTTPS, declared. No injection, hidden content or reviewer text (re-scan: 0 hits). `filesystem.read: working-folder` is harmless (no file reads are described).
