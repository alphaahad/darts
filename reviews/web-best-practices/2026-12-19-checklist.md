# Review checklist: `web-best-practices`

- **Skill:** Web Best Practices (`web-best-practices`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/tech-leads-club/agent-skills @ `790fa0e270b08398d381de1d759c1883d7daf810` (path `packages/skills-catalog/skills/(quality)/web-best-practices`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Tech Leads Club
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) plus `CHANGES.md` (created by this review) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits on intake; after the fix the re-scan of the final folder has 0 hits, 0 hard failures.
- **Category (final):** primary `engineering/frontend`, also `engineering/security`, `engineering/code-review`; audience professional; level intermediate; task check.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** Modified - see `CHANGES.md` and the notice at the top of `SKILL.md` (replaced the compromised polyfill.io recommendation); `modified: true`, `changes_file: CHANGES.md`.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | Pass | See capabilities; no package is bundled. |
| E. Network | Pass | No network call is made by the skill itself. |
| F. Credentials and personal data | Pass | No credential store or unnecessary personal data; see notes. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

- FIXED: the skill recommended loading polyfills from polyfill.io, which changed hands and served malware in 2024; replaced with a self-hosted example.
- The LICENSE carries a dual-licensing note: repository code MIT, SKILL.md content CC-BY-4.0 unless the individual skill file says otherwise. This SKILL.md frontmatter says `license: MIT`, so MIT is recorded.
- All example domains (example.com, api.example.com, trusted-cdn.com, ...) are illustrative placeholders in code samples, not endpoints the skill contacts.
- `npm audit` suggestions are ordinary local developer commands.

**Human sign-off:** pending (named maintainer required).
