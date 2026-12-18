# Review checklist: `demo-clip-storyboard`

- **Skill:** Demo Clip Storyboard (`demo-clip-storyboard`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/demo-clip-storyboard`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE` (1071 bytes) · `SKILL.md` (3942 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/demo-clip-storyboard/2026-12-19-scan.json` - 0 hard failures, 1 findings. Soft findings disposition: R11 shell-pattern at SKILL.md:59 - package install (check pinning): - **Opening with the install.** Nobody stops scrolling for `npm install`..
- **Category (final):** primary `design/photo-video`, also `["marketing/product-marketing"]`. Primary role verified against taxonomy: content fits `design/photo-video`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** See `CHANGES.md` (`modified: true`); a notice is at the top of each changed file.
- **Content hash:** recomputed for the hosted copy after modification; the scan report records the pre-change download.
- **Notes:** Class A: instructions only, no bundled code, no network. The scan's R11 shell-pattern hit is a false positive: the line is anti-pattern prose (“Nobody stops scrolling for `npm install`”), not an install instruction.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream repository is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use by the agent; external links in the text are references the user may follow, not endpoints the agent contacts. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no sandbox test required. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

All files in the folder were read in full. No instruction in the skill tries to steer the review; any quoted external text is treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
