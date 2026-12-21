# Review checklist: `landing-page`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/emotixco/claude-skills-founder @ `638a68f6e8b1c5900e76ee76181e048e36384aea` (path `plugin/skills/landing-page`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `8248a8966cec09198a781e10fdedd015b763446f4eb45846c15114c031fc1e57` (prepared version, after the fix below)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 92 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings.
- Upstream told the agent to read and follow `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, a file outside this skill. **Fixed**: line removed.
- Reads optional `founder/*.md` notes and saves `founder/landing-page.md` in the working folder.
- Explicitly forbids invented testimonials (FTC note). R1-R7, R24: none.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write `working-folder` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

Yes (`modified: true`, `changes_file: CHANGES.md`): see CHANGES.md. Notice added at the top of `SKILL.md`.
