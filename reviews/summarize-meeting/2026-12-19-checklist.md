# Review checklist: `summarize-meeting`

- **Skill:** Summarize Meeting (`summarize-meeting`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/phuryn/pm-skills @ `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef` (path `pm-execution/skills/summarize-meeting`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Pawel Huryn
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `business/project-management`, also `everyday/organising`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). It optionally suggests a web search for context; no domain is named and nothing is fetched automatically. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use is required; the optional web-search hint is handled by the harness. |
| F. Credentials and personal data | Pass | No credential access; only the user's own transcript is processed. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Pawel Huryn credited with a link to the exact reviewed commit. |

## Notes

Writes the summary markdown file to the working folder. `$ARGUMENTS` is a template placeholder for the user's input, not a hidden instruction.

**Human sign-off:** pending (named maintainer required).
