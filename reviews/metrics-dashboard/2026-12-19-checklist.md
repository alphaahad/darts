# Review checklist: `metrics-dashboard`

- **Skill:** Metrics Dashboard (`metrics-dashboard`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/emotixco/claude-skills-founder @ `638a68f6e8b1c5900e76ee76181e048e36384aea` (path `plugin/skills/metrics-dashboard`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Emotix
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `data/bi`, also `business/founder`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access; reads the user's own founder files. |
| G. System integrity | Pass | Writes only `founder/metrics-dashboard.md` in the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Emotix credited with a link to the exact reviewed commit. |

## Notes

It references `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md`, which belongs to the author's plugin and is not part of this download; the skill still works without it, but that convention file is where formatting rules would live. Business advice, not a regulated field.

**Human sign-off:** pending (named maintainer required).
