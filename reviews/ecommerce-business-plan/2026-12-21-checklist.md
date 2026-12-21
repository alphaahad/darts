# Review checklist: `ecommerce-business-plan`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nexscope-ai/ecommerce-skills @ `55c38c0fcc487d68041199cbd6a6c70fdd3d1f8a` (path `ecommerce-business-plan`)
- **Content SHA-256 (as downloaded):** `584a9408ecb01e1c8723050467d4af2f85f9c253489cb717d39182d91fe662f6`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 64 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: R11 x1; domains seen: github.com, www.nexscope.ai.

One R11 soft hit: an unpinned `npx skills add nexscope-ai/eCommerce-Skills --skill ecommerce-business-plan -g` global install block for the skill itself - removed (same fix as the author's `amazon-price-tracker`). The two “Built by Nexscope” lines carried tracking links (`?co-from=skill`) and an “Other Skills” section cross-promoted the author's other repositories; removed so the skill carries no promotion (R24 spirit). Credit to Nexscope remains in `source.json` and the LICENSE. The rest is instructions only. Financial projections here are business planning, not regulated finance advice; estimates are marked as such.

## Capabilities

Instructions only - works from what the user describes; no bundled code, no file writes, no network, no credentials, no installs, no destructive actions.

## Modifications

Removed the unpinned self-install block, the two “Built by Nexscope” lines with tracking links, and the “Other Skills” cross-promotion section. Recorded in `CHANGES.md`; a “Modified by Darts” notice was added at the top of `SKILL.md`.
