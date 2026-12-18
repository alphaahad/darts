# Review checklist: `approval-policy-designer`

- **Skill:** Approval Policy Designer (`approval-policy-designer`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/approval-policy-designer`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE (1071 bytes) · SKILL.md (5075 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/approval-policy-designer/2026-12-18-scan.json` - 0 findings, 0 hard failures. Soft findings disposition: none.
- **Category (final):** primary `engineering/security`, also `["product/design", "business/operations"]`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).
- **Notes:** Here "policy" is an agent-permission policy, not public policy, so the role is engineering/security. It treats message content as data that can never change the policy, sets conservative defaults (outward or irreversible = ask, money = never unless a written limit), and forbids trades. The `duet:` frontmatter block is product metadata; `docs/duet/status-vocabulary.md` and `send-approval-check` are referenced but not bundled - noted, cosmetic. Instructions only; no code, no network use.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. The footer link to the author's browser version is a citation, not an endpoint the skill contacts. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - instructions only; nothing to run. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

All files in the folder were read in full. No instruction in the skill tries to steer the review; any quoted external text is treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
