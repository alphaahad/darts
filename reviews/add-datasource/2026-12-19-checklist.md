# Review checklist: `add-datasource`

- **Skill:** Add Data Source (`add-datasource`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093` (path `plugins/code-apps/skills/add-datasource`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) Microsoft Corporation.
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `engineering/fullstack`, also `data/spreadsheets`. Target role corrected from data/spreadsheets: it is a connector router for Power Apps development.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour (router skill); no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None; the routed skills come from the same plugin. |
| E. Network | N/A | No URL or service call in this skill; the routed connector skills perform the actual connections. |
| F. Credentials and personal data | Pass | No credential access in this skill. |
| G. System integrity | Pass | No persistent changes; no privilege elevation; no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Microsoft credited with a link to the exact reviewed commit. |

## Notes

References `../../shared/shared-instructions.md` from the parent plugin, not part of this download. The router itself is harmless; the connectors it points to are separate skills that would each need their own review.

**Human sign-off:** pending (named maintainer required).
