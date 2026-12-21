# Review checklist: `dashboard-builder`

- **Skill:** Dashboard Builder (`dashboard-builder`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/inbharatai/claude-skills @ `02077f8b2c05946a71fa087dee6d614c0b4e4e0d` (path `skills/dashboard-builder`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 InBharat AI
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `data/bi`, also `product/analyst`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | Pass with note | It names python, streamlit and plotly as required, but no install command and no version pin; nothing is installed by the agent. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | InBharat.ai credited with a link to the exact reviewed commit. |

## Notes

Generic guidance rather than a step-by-step procedure: the examples are illustrative, so usefulness rests on the conventions it lists. Not a safety issue.

**Human sign-off:** pending (named maintainer required).
