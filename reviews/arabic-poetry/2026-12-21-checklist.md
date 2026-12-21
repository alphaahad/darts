# Review checklist: `arabic-poetry`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/moshe-ship/hurmoz @ `e053ba8a324984b326710769151d4ae155e40041` (path `arabic-poetry`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `567fb4c58d40e12b45379db4e106575afc7da2849246d8756f051ebb6448706e`
- **Risk class:** C
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 85 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings; one domain, www.aldiwan.net (Arabic poetry encyclopaedia), via `curl -s` GET search. Needed for the stated purpose (finding verses); sends only the search keyword.
- No hidden/bidi Unicode (checked); text is Arabic.
- Rules include 'do not attribute verses to a poet without being sure'. R1-R7, R24: none.
- Quality note: heading says 16 metres, table lists 8.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: ["curl"]` · filesystem read `none`, write `none` · network `["www.aldiwan.net"]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None (`modified: false`). Files copied verbatim.
