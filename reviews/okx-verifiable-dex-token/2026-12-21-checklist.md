# Review checklist: `okx-verifiable-dex-token`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/internet-court/internet-court-skill @ `7b47cc1d79e1644903b331c55e63c1ae504664b2` (path `vendored/primus/onchainos-verifiable-skills/skills/okx-verifiable-dex-token`)
- **Content SHA-256:** `6c67e9a0df4ab1c727859e1644621213d106ea867daaef047ded88fd752051fa`
- **Risk class:** n/a (not hosted)
- **Verdict:** **Dropped** - vendored copy, not the original author's repository

## Files read

| File | Size | Read in full |
|---|---|---|
| `agents/openai.yaml` | 7 lines | yes |
| `LICENSE` | 31 lines | yes |
| `SKILL.md` | 245 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

Provenance (AGENTS.md, R22): the candidate sits under `vendored/primus/onchainos-verifiable-skills/` in `internet-court/internet-court-skill`, which redistributes other people's skills. Its repo-root MIT `LICENSE` says it applies ONLY to Internet Court-authored parts and does NOT apply to anything under `vendored/`; the per-skill licence file for this vendored skill was not part of the download. Take it from the original Primus repository instead. Content notes for a future intake: Class C (web3.okx.com plus Primus zkTLS attestation), depends on a companion `primus-zktls-core-sdk` skill and on `../../references/*` files outside the folder, and crypto token data is a regulated-finance topic needing an R23 boundary.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
