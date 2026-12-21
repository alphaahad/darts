# Review checklist: `character-sim`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/haowjy/creative-writing-skills @ `d9fbc565c208a4c0cef37bc022a466d8c1ae8689` (path `plugin/agy/skills/character-sim`)
- **Licence:** Apache-2.0 (`LICENSE`)
- **Content SHA-256:** `484b50a5cb39037884b38c391d3ea6993434432ac5b0888ef26afe171d41386f`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 201 lines | yes |
| `SKILL.md` | 25 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings.
- Role-play is bounded to a fiction character from the author's own notes; it does not ask the agent to drop its own values or safety rules (contrast with rejected `creative-writing-coach`). Steps out of character when the caller asks.
- Reads character/style files in the working folder. R1-R7: none. No NOTICE file upstream.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write `none` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None (`modified: false`). Files copied verbatim.
