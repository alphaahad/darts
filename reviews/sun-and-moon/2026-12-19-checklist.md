# Review checklist: `sun-and-moon`

- **Skill:** Sun and Moon Times (`sun-and-moon`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/sun-and-moon`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE` (1071 bytes) · `SKILL.md` (4822 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/sun-and-moon/2026-12-19-scan.json` - 0 hard failures, 0 findings. Soft findings disposition: none.
- **Category (final):** primary `everyday/hobbies`, also `["design/photo-video", "everyday/travel"]`. Primary role verified against taxonomy: content fits `everyday/hobbies` (corrected from the pool default design/photo-video).
- **Capabilities summary:** `{"executes_code": ["curl"], "filesystem": {"read": "none", "write": "none"}, "network": ["api.open-meteo.com", "api.sunrise-sunset.org", "geocoding-api.open-meteo.com", "wttr.in"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** See `CHANGES.md` (`modified: true`); a notice is at the top of each changed file.
- **Content hash:** recomputed for the hosted copy after modification; the scan report records the pre-change download.
- **Notes:** Class C, not A: the skill instructs the agent to run named curl calls against sunrise-sunset.org, Open-Meteo (forecast and geocoding) and wttr.in for the moon phase. All are keyless public HTTPS services declared in source.json; only coordinates/place names and dates are sent; no credential, no telemetry. The scan's suggested_min_class A reflects that no code is bundled; network use is what raises the class.
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream repository is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | Pass | The four domains are declared in source.json; all HTTPS, keyless, no telemetry; only place names, coordinates and dates are sent. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Class C - sandbox test still to run at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

All files in the folder were read in full. No instruction in the skill tries to steer the review; any quoted external text is treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
