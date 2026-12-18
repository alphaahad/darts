# Review checklist: `dependency-conflict-resolver`

- **Skill:** Dependency Conflict Resolver (`dependency-conflict-resolver`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/dependency-conflict-resolver`, retrieved 2026-12-19)
- **Content SHA-256:** `52ecd39c513fec642ef7b02cca73f204654caba5e3e656bfc3e31e02a8d56a00` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** MIT (`LICENSE` copied verbatim; copyright: Copyright (c) 2026 Mohit Aggarwal)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `engineering/devops` (cluster target `engineering/security` corrected: it resolves build/dependency environments), also `["engineering/backend"]`; audience `["professional"]`, level `intermediate`, task `["check", "plan"]`.
- **Capabilities:** `executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** None - copied verbatim (`modified: false`).
- **Sandbox:** not required (Class A). Second review: not required.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 1071 | yes |
| `SKILL.md` | 2984 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: A).
- Soft findings: R11 shell-pattern on `SKILL.md:53` - an example trigger phrase, not a command the skill runs; no package is installed.
- Domains found: mohitagw15856.github.io (the author's "Run this skill in your browser" link at the end of SKILL.md - a reference URL, not a call the skill makes; declared network is empty).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; author Mohit Aggarwal credited with a link. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A - no bundled code. |
| D. Dependencies | N/A - none bundled. |
| E. Network | N/A - no network use; the links in the document are references, not calls. |
| F. Credentials and personal data | Pass | No credential store, key or browser data access; no personal data collected beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A - Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

The scanner's R11 hit is an example trigger phrase ("npm install fails..."), not an install the skill performs. Its advice ranks --force / --legacy-peer-deps last, as masking.

**Human sign-off:** pending (named maintainer required).
