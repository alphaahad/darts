# Review checklist: `founding-data-scientist`

- **Skill:** Founding Data Scientist (`founding-data-scientist`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/with-logic/crew-skills @ `ea68cc4761530777ceb13e0c5e0ea028b068f22a` (path `founding-data-scientist`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 LOGIC, Inc.
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `data/scientist`, also `engineering/ml-ai`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). `allowed-tools` names Read, Search, Grep, Glob, Bash, AskUserQuestion and WebSearch but the body does not instruct web fetches. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No domain is referenced and nothing is fetched automatically. |
| F. Credentials and personal data | Pass | No credential access; it reviews the user's own data and code. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | LOGIC, Inc. credited with a link to the exact reviewed commit. |

## Notes

A long (787-line) review-mode instruction set with structured gates and required outputs; it asks the user to approve the mode before proceeding, which keeps the user in control. No safety concerns found.

**Human sign-off:** pending (named maintainer required).
