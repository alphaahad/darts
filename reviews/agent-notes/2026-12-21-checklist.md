# Review checklist: `agent-notes`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/cherryhq/cherry-studio @ `099aa6c3b0b4a16dad7f76d7f1c2c4a771ad3fb2` (path `.agents/skills/agent-notes`)
- **Content SHA-256:** `ea449341d4d075fddf939fcf17b0991e118acfc5fc5460cff40e985de11ae89e`
- **Risk class:** n/a (not hosted)
- **Verdict:** **Dropped** - project-internal; not usable outside the Cherry Studio repository

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 661 lines | yes |
| `SKILL.md` | 48 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

The skill governs Cherry Studio's own Agent Note / Spec process: its first instruction is to read `../../notes/README.md` (outside the folder, not hosted, R9), and its steps depend on that repo's `pnpm` scripts (`agent-notes:check-transition`, `docs:check-notes`, `change:scope`) and on the `gh-stack` / `gh-create-pr` skills. Removing the dangling reference would leave nothing a user outside that repository can run. AGPL-3.0, no scanner findings, no safety problem - dropped for lack of standalone use.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
