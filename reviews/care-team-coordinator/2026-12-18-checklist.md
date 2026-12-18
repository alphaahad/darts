# Review checklist: `care-team-coordinator`

- **Skill:** Care Team Coordinator (`care-team-coordinator`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/care-team-coordinator`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 at intake (`LICENSE` (1071 bytes) · `SKILL.md` (5148 bytes)) - read as untrusted data; nothing was run, imported or installed. `SKILL.md` was then edited (see Modifications).
- **Automated scan:** 0 hard failures; hard failures overall 0. Soft findings disposition: None - no soft findings; 0 hard failures.
- **Category (final):** primary `health/patients`, also `["everyday/family"]`.
  Target role corrected from health/clinicians to health/patients: this is care coordination for patients and their caregivers, not a clinical tool.
- **Content hash:** the `content_sha256` in `source.json` is the hash of the final hosted folder (after the modification, including `CHANGES.md`), computed with the same rule as `scripts/scan_skill.py`; the copied `2026-12-18-scan.json` is the intake scan of the original.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** `SKILL.md` edited (boundary note + top notice) and `CHANGES.md` added; `modified: true`, `changes_file: CHANGES.md`.
- **R23 (regulated field):** Regulated market (health). R23 wording was missing, so a one-line professional-advice boundary was added to the output format (MIT allows changes; recorded in `CHANGES.md`, notice added at the top, `modified: true`).
- **Promo/citation link:** The author's browser-run link at the end (`mohitagw15856.github.io`) is kept verbatim; it is a citation, not contacted by the skill.
- **Sandbox:** N/A (Class A - no code, no network).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no code, no network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

All files in the folder were read in full. No instruction in the skill tries to steer the review; the browser-run line is treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
