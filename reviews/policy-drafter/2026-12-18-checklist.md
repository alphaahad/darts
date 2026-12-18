# Review checklist: `policy-drafter`

- **Skill:** Policy Drafter (`policy-drafter`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/policy-drafter`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE` (1071 bytes) · `SKILL.md` (5968 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings []. Soft findings disposition: none - the scan reports no findings.
- **Category (final):** primary `business/operations`, also [`people/hr-ops`].
  Target role corrected from `public/policy` to `business/operations`. The skill drafts internal company policy - operations work with HR ops - not public policy.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).
- **Promo/citation link:** The author's browser-run link at the end (`mohitagw15856.github.io`) is kept verbatim; it is a citation, not contacted by the skill.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use; the only URL is the author's browser link, which is not contacted. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no execution. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

The body links `../template-designer/SKILL.md` (a sibling skill not bundled in this folder); the link is informational and is not followed.

All files in the folder were read in full. No instruction in the skill tries to steer the review; the content was treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
