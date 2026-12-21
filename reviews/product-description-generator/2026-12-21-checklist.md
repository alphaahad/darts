# Review checklist: `product-description-generator`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nexscope-ai/ecommerce-skills @ `55c38c0fcc487d68041199cbd6a6c70fdd3d1f8a` (path `product-description-generator`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `7cdb617345bcb0030e737c5146d123c3ce207b131f994235dc206b381a442f02` (prepared version, after the fix below)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 374 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan (upstream): 2 shell-pattern hits, unpinned `npx skills add ...` installs (R11). **Fixed**: Installation section removed.
- R24/promotion: cross-promotion of the author's other skills inside the user-facing prompt template, an upsell in Limitations and a referral-tagged footer link. **Fixed**: removed; Limitations reworded to state the real limit.
- Uses the agent's own web_fetch/web_search on competitor or listing URLs the user supplies; no bundled network code, so Class A, matching earlier Nexscope precedent.
- Excludes competitor brand names from output. R1-R7: none.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `none`, write `none` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

Yes (`modified: true`, `changes_file: CHANGES.md`): see CHANGES.md. Notice added at the top of `SKILL.md`.
