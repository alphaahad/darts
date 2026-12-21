# Review checklist: `antislop-copywriting`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/miqdadbadjuber/anti-slop @ `37bbd153a9b41714acf04772ed0b6cb20660a234` (path `skills/antislop-copywriting`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `d6119a279d112bd2d02b765454f42a9427327110d4c0f347ee76e4c84c19e2ae`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 671 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings.
- References a companion core file `antislop.md` (rule numbers R-02, R-16 etc.) that is not part of this skill; the patterns are self-explanatory without it, so this is a usability note, not a safety issue. Recorded for the maintainer.
- `allowed-tools: Read, Write, Edit, Glob, Grep`: edits copy files in the working folder only.
- R1-R7, R24: none. Strong anti-fabrication rules.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write `working-folder` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None (`modified: false`). Files copied verbatim.
