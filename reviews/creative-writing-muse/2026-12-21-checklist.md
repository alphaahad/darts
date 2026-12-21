# Review checklist: `creative-writing-muse`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/haowjy/creative-writing-skills @ `d9fbc565c208a4c0cef37bc022a466d8c1ae8689` (path `plugin/agy/skills/creative-writing-muse`)
- **Licence:** Apache-2.0 (`LICENSE`)
- **Content SHA-256:** `f21e9151e1e314ebca5bfa8010f0434f648deb650aaa7257aff70184c34635a9`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 201 lines | yes |
| `SKILL.md` | 19 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings.
- Short mode-switch skill that defers to `/story-workflow` and suggests `/project-setup` (companion skills, not included). Description says so.
- R1-R7: none. No NOTICE file upstream.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write `none` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None (`modified: false`). Files copied verbatim.
