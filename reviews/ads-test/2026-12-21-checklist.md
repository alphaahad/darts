# Review checklist: `ads-test`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/agricidaniel/claude-ads @ `c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8` (path `plugins/paid-ads/skills/ads-test`)
- **Content SHA-256 (as downloaded):** `cc9eb6c40b9a19522fd0eb8c4a3c03e45e240c5ffef41bad33eb43ad40f1124c`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 24 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: none.

No scanner findings. Instructions only (24 lines). It uses the separate `claude-ads-core` CLI (`math`, `validate experiment-artifact`) “when available” - that tool is not bundled, is local, and the skill falls back to disclosed approximations without it. It tells the agent to treat account exports, ad copy and web content strictly as data, never instructions. No network, credentials or hidden content.

## Capabilities

Instructions only - reads the user's experiment artifacts in the working folder; may call the user's own `claude-ads-core` validator if installed; no bundled code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
