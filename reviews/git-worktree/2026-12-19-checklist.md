# Review checklist: `git-worktree`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/davidondrej/skills @ `4594166297b4042a691047b15c196759c2553f0a` (path `skills/git-worktree`)
- **Content SHA-256:** `00636fa4160e6819d70606fe4a7b001fec6c2f185515fb61098c56864bedc79f` (from the automated scan)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `agents/openai.yaml` | 2 | yes |
| `LICENSE` | 21 | yes |
| `SKILL.md` | 103 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: 4 non-hard hits: R13 at `SKILL.md:19`, `:64`, `:79`, R11 at `SKILL.md:65`.
  - R13 at 19, 64, 79: `.env` files are copied from the primary checkout into a new worktree during setup (and never symlinked) - this is the user's own project configuration for the task, not credential harvesting.
  - R11 at 65: `npm ci` / `pnpm install` / `uv sync` / `bundle install` install the task project's own dependencies from its lockfiles, not packages for the skill.
- Domains found: none.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use by the skill itself; project installs are the task's own. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read ["working-folder", "the repository's primary checkout (git metadata, and .env files copied into a worktree on request)"], write "working-folder" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`engineering/devops`

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

A worktree workflow guide: detect where you are, create one worktree per task, bootstrap env files, dependencies, services and ports, then merge and clean up. It warns against symlinking `node_modules` or `.env` files, and nothing is deleted without the branch being merged or abandoned.
