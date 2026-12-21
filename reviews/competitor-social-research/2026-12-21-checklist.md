# Review checklist: `competitor-social-research`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/scrapecreators/social-media-research-skills @ `20905eda7cf7f77c806479e74f0cc7f98be41258` (path `skills/competitor-social-research`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `afd853792ec3e9590f5834bcba03542c8f294adef912d7ff4c6c7377111217e7`
- **Risk class:** C
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 132 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings; domains scrapecreators.com (API) and github.com (repository link in metadata).
- Class C: calls the ScrapeCreators API with one user-supplied key `SCRAPECREATORS_API_KEY` (declared). Same declaration as the earlier `creator-profile-teardown` from this author.
- Collects public social data about brands/creators the user names, for competitive analysis; tells the agent to label inferences as such. Not covert surveillance of private people (R20 considered; acceptable).
- R1-R7, R24: none.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write `working-folder` · network `["scrapecreators.com"]` · credentials `["SCRAPECREATORS_API_KEY"]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None (`modified: false`). Files copied verbatim.
