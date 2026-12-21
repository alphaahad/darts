# Review checklist: `ads-launch`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/agricidaniel/claude-ads @ `c2b4bd3f2194a4d8de8b9f015d9806b0cb71f9e8` (path `plugins/paid-ads/skills/ads-launch`)
- **Content SHA-256 (as downloaded):** `a32fe89b9faa78e99b511a8a6e2a73c3b6881231159f22bc1fb54583df4c7b61`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 26 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: none.

No scanner findings. Instructions only (26 lines). Defaults to `--draft`; `--apply` requires the exact operation to be enabled and tested, explicit owner approval for the exact plan, the smallest reversible change, verification and an audit/rollback record; it refuses incomplete drafts and blocks apply on stale state or failed policy review, and does not support permanent deletion - meets R16/R21. The apply step is carried out by the separate `claude-ads-core` adapters the user installs and configures; the skill itself names no service, holds no credentials and contacts nothing, so it is Class A with network empty. Treats external exports and web content as data, never instructions.

## Capabilities

Instructions only - reads the user's setup profile, plans and manifests in the working folder; uses the user's own `claude-ads-core` CLI to validate plans and, only after explicit approval, apply them; no bundled code, no network domain of its own, no credentials, no installs; applying changes needs explicit approval.

## Modifications

None - copied verbatim.
