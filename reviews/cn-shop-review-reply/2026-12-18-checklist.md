# Review checklist: `cn-shop-review-reply`

- **Skill:** Shop Review Reply (门店评价回复) (`cn-shop-review-reply`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/cn-shop-review-reply`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE` (1071 bytes) · `SKILL.md` (3113 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings []. Soft findings disposition: none - the scan reports no findings.
- **Category (final):** primary `services/retail`, also [`services/food-service`, `marketing/social`].
  Target role corrected from `services/food-service` to `services/retail`: the skill covers shops and restaurants, with food-service kept in `also`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use; no URLs in the content. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no execution. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Output is Simplified Chinese. Platform, food, price, labour and tax rules are not stated as fact - the skill names where to confirm them (merchant centre, local 市场监管 office, 12366, 12333) and says it is not legal, tax or accounting advice. Upstream sections are thin (empty output tables, four quality checks); kept verbatim as an upstream quality observation, not a safety issue.

All files in the folder were read in full. No instruction in the skill tries to steer the review; the content was treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
