# Review checklist: `socratic-tutor`

- **Skill:** Socratic Tutor (`socratic-tutor`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/janestreet/agent_skills @ `45a7e47ad18b692e0df94df5619bc38b482f3d51` (path `socratic-tutor`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Jane Street Group, LLC <opensource-contacts@janestreet.com>
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE.md`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `education/tutors`, also `everyday/learning`; audience students, everyone; level beginner; task learn.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "none", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | Pass | See capabilities; no package is bundled. |
| E. Network | Pass | No network call is made by the skill itself. |
| F. Credentials and personal data | Pass | No credential store or unnecessary personal data; see notes. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

- Conversational tutoring only: no file access, no code, no network.
- Strict evaluation rules (levels earned, no flattery) are sound pedagogically and harmless.

**Human sign-off:** pending (named maintainer required).
