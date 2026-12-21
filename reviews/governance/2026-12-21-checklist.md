# Review checklist: `governance`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/plugin87/ux-ui-agent-skills @ `d0ee2fa38edea5eba0b3d3a4a43f6b7e9ab923a6` (path `.claude/skills/governance`)
- **Content SHA-256:** `e1abf8445cf47d077b44d0b37f735fbb89e7ba967670506d24b4de29ba0297b5`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 44 lines | yes |

## Findings disposition

Scanner: two R11 hits and one R14 hit. R11: both `npx` lines are pinned (`ux-ui-agent-skills@3.1.1`, `skills@1.7.6`) and are installation advice for the human, not run by the skill - installs_packages is []. R14: step 5 says to wire a new file into the kit's `CLAUDE.md` file-reference map; that is the design-system repository's own router document inside the working folder, edited only as part of a change the user asked for, not the agent's global settings or memory - acceptable. When the kit is missing the skill switches to an explicit guidance-only mode that forbids citing unopened files or stating unmeasured numbers. The kit's `validate_tokens.py` gate is not part of this folder and is only run if the user's kit provides it.

## Capabilities

Instructions only - reads and updates design-system files (specs, changelog, CLAUDE.md map) in the working folder; no bundled code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
