# Review checklist: `project-bootstrapper`

- **Skill:** Project Bootstrapper (`project-bootstrapper`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mhattingpete/claude-skills-marketplace @ `c4dccf248cb69231b654574feadd5ecc883b8d7d` (path `productivity-skills-plugin/skills/project-bootstrapper`, retrieved 2026-12-19)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: not stated in the licence file (null); no `NOTICE` file present
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 1 soft R13 mention (`.env.example` template), 0 hard failures.
- **Category (final):** primary `engineering/devops`, also `engineering/fullstack`. Target role corrected from data/spreadsheets: it is project scaffolding, not spreadsheet work.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; `LICENSE` copied verbatim; no `NOTICE` file exists upstream. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). It shows the plan and asks for approval before implementing. |
| C. Code | N/A | No bundled code; ordinary commands (`git init`, `npm init`) only. |
| D. Dependencies | Pass with note | It may configure package managers and lock files but names no install command; any install would be ordinary project tooling chosen by the user. |
| E. Network | N/A | No network use in the skill itself. |
| F. Credentials and personal data | Pass with note | The `.env` hit is an `.env.example` template it creates - no secret is read or written. |
| G. System integrity | Pass | Writes stay in the project working folder, including its git hooks; no privilege elevation; no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | mhattingpete credited with a link to the exact reviewed commit. |

## Notes

The hooks and CI files it creates live inside the project folder, so they are working-folder changes, not system persistence. Apache-2.0: no `NOTICE` to carry.

**Human sign-off:** pending (named maintainer required).
