# Review checklist: `slop-outline`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/dannymac180/skills @ `a2d3ed4bec23a5ca2fb32507a192416cb799d20d` (path `slop-editor/skills/slop-outline`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `efe1076cc6a77f47563ce174c7a72bd727067207b0bca625eea305f58fb0052d`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 18 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings.
- Manual-only (`disable-model-invocation: true`). Reads `brief.md`, writes `outline.md` in the working folder.
- Role corrected from media/creative-writing to everyday/writing-help: it outlines non-fiction pieces.
- R1-R7: none.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write `working-folder` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None (`modified: false`). Files copied verbatim.
