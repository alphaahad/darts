# Review checklist: `sprint-plan`

- **Skill:** Sprint Plan (`sprint-plan`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/phuryn/pm-skills @ `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef` (path `pm-execution/skills/sprint-plan`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Pawel Huryn
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `business/project-management`, also `product/program`; audience professional; level intermediate; task plan.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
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

- Reads user-provided backlog/velocity files and saves a markdown plan; no commands, no network.
- The one URL is Further Reading (author's blog) - documentation, not a contacted endpoint.

**Human sign-off:** pending (named maintainer required).
