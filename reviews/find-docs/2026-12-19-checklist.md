# Review checklist: `find-docs`

- **Skill:** Find Docs (`find-docs`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mxyhi/ok-skills @ `17e633f4ef452d8a0adc716074ab48a0245f09d1` (path `find-docs`, retrieved 2026-12-19)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated in the licence text
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) plus `CHANGES.md` (created by this review) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 18 R11 hits on intake (`npx ctx7@latest` and an unpinned global install); after the fix the re-scan of the final folder has 1 hit, 0 hard failures: the pinned `npm install -g ctx7@0.13.6`.
- **Category (final):** primary `engineering/fullstack`, also `engineering/backend`, `engineering/frontend`; audience professional; level beginner; task learn.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": ["ctx7@0.13.6"], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** Modified - see `CHANGES.md` and the notice at the top of `SKILL.md` (pinned the Context7 CLI (no `@latest` runtime download)); `modified: true`, `changes_file: CHANGES.md`.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; licence file copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | Pass | See capabilities; no package is bundled. |
| E. Network | Pass | No network call is made by the skill itself. |
| F. Credentials and personal data | Pass | No credential store or unnecessary personal data; see notes. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

- FIXED: every `npx ctx7@latest` call (which downloads and runs unpinned code at each run) was replaced by the pinned Context7 CLI `ctx7@0.13.6` (R11).
- The remaining R11 hit is the one-time pinned install command - an exact version, declared in `installs_packages`.
- The skill tells the agent not to send secrets or proprietary code in queries; it handles no credential itself.
- Queries are sent to the Context7 service through the CLI; no domain appears in the text, so `network` is empty.

**Human sign-off:** pending (named maintainer required).
