# Review checklist: `aso-audit`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/exiao/skills @ `7d2be64a30ac482615c46612e5d1e52d2ec5e0e0` (path `app-store/aso/aso-audit`)
- **Content SHA-256:** `3c847f228068d419cc2b4d1b4d32f481bafb6e735f1d07bfcd4115304f7ab3c5`
- **Risk class:** C
- **Verdict:** **Dropped** - no licence

## Files read

| File | Size | Read in full |
|---|---|---|
| `SKILL.md` | 249 lines | yes |

## Findings disposition

No licence found: no LICENSE in the skill folder or the downloaded repository root, and the frontmatter declares none. Under CREDITS.md §2 unlicensed work is all rights reserved - link only, never hosted. Content was read in full: an App Store Optimization audit guide that calls the DataForSEO API with `$DATAFORSEO_AUTH_BASE64` (would have been Class C, network api.dataforseo.com, one user-supplied credential). No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
