# Review checklist: `conversion-copywriting`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/guia-matthieu/clawfu-skills @ `4108f5c010ccaa8b5707fa05ca1d888ae167e548` (path `skills/content/conversion-copywriting`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `455ab49a2126b4e6a6f9195b84d3411357fb19dc4428dfdd45725536c00bd2b0` (prepared version, after the fix below)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 446 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings.
- R19 (description vs content): the upstream "What Claude Does" table and "Skill Boundaries" section described audio/video production (copy-paste error from another skill). **Fixed** with copywriting equivalents, including 'never invent proof'.
- `metadata.mcp-server` names the author's npm package; nothing is installed or run.
- References a `sources/books/...` file that is not part of this skill (citation only).
- R1-R7, R24: none.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `none`, write `none` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

Yes (`modified: true`, `changes_file: CHANGES.md`): see CHANGES.md. Notice added at the top of `SKILL.md`.
