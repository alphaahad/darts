# Review checklist: `fundraising-memo`

- **Skill:** Fundraising Memo (`fundraising-memo`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/fundraising-memo`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE (1071 bytes) · SKILL.md (5564 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/fundraising-memo/2026-12-18-scan.json` - 0 findings, 0 hard failures. Soft findings disposition: none.
- **Category (final):** primary `business/founder`, also `["finance/investment-research"]`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** Yes - R23 boundary line added to `SKILL.md`; see `CHANGES.md` and the notice at the top of the file (`modified: true`).
- **Notes:** This is startup/VC fundraising, not nonprofit fundraising, so the role is business/founder. Finance-adjacent: no boundary line was present, so the minimal R23 fix added one (drafting aid, not investment/legal/financial advice; terms and securities law need a qualified lawyer or accountant). No code, no network use.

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
