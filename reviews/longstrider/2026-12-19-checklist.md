# Review checklist: `longstrider`

- **Skill:** Longstrider (`longstrider`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/hmbown/wizards-of-the-ghosts @ `1f2e6a08f510d977ab86b6f145f2e9458b823e55` (path `generated/hermes/actions-access-and-automation/longstrider`, retrieved 2026-12-19)
- **Licence:** CC0-1.0 (`LICENSE` in the skill folder, copied verbatim); copyright: waived (null)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `engineering/backend`, also `engineering/devops`. Target role corrected from data/bi: it is a performance-optimisation skill, not a dashboard one.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; CC0-1.0 allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | Pass | It states no extra runtime dependencies. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Hunter Bown credited with a link to the exact reviewed commit. |

## Notes

The "spell" framing is a metaphor for a disciplined optimisation procedure; the procedure itself (profile first, smallest effective change, measure before/after) is concrete. CC0 means no attribution is required, but the author is credited anyway.

**Human sign-off:** pending (named maintainer required).
