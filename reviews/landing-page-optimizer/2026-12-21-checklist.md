# Review checklist: `landing-page-optimizer`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/guia-matthieu/clawfu-skills @ `4108f5c010ccaa8b5707fa05ca1d888ae167e548` (path `skills/content/landing-page-optimizer`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `55c1a5796108f428912abed71d7ad7dae91ebb1122e835d66d85eed83c105d8f` (prepared version, after the fix below)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 701 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings.
- R19: upstream "What Claude Does" table and "Skill Boundaries" described audio production (copy-paste error). **Fixed** with landing-page equivalents, including 'never invent proof'.
- Example pages contain illustrative numbers (e.g. '12,000+ teams'); the fixed boundaries section now says real proof must come from the user.
- R1-R7, R24: none.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `none`, write `none` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

Yes (`modified: true`, `changes_file: CHANGES.md`): see CHANGES.md. Notice added at the top of `SKILL.md`.
