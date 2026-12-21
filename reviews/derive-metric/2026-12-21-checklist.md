# Review checklist: `derive-metric`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093` (path `plugins/process-intelligence/skills/derive-metric`)
- **Content SHA-256 (as downloaded):** `a89460b47ed72e2cd98079d401055fed27b5d589e7692bf2075ba8bbbafb159f`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 56 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: none.

No scanner findings. Instructions only; `allowed-tools` is `Read, AskUserQuestion`. It calls the user's configured Process Mining MCP tools (`get_cases_with_metrics_v2`, `validate_custom_metric_formula`, ...), which are read/validate operations - it states that no create/save tool exists and validation neither executes nor saves anything. The MCP server is the user's configuration, so no domain belongs to the skill (same treatment as `investigate-process` from the same plugin). Bounded retries (three validation attempts). Four links to `../../references/*.md` point outside this folder and were replaced with plain text (R9).

## Capabilities

Instructions only - reads process metadata through the user's own MCP tools and asks the user before computing undefined measures; no bundled code, no file writes, no network domain of its own, no credentials, no installs, no destructive actions.

## Modifications

Replaced four links to the plugin's shared `../../references/` files (not included) with plain text. Recorded in `CHANGES.md`; a “Modified by Darts” notice was added at the top of `SKILL.md`.
