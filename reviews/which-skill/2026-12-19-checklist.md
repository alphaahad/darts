# Review checklist: `which-skill`

- **Skill:** Which Skill (`which-skill`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/which-skill`, retrieved 2026-12-19)
- **Content SHA-256:** `7d8b6241e978e79fa9fe0abadfbb9cb68e6a52dd28b409f4caeab20770f015c0` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** MIT (`LICENSE` copied verbatim; copyright: Copyright (c) 2026 Mohit Aggarwal)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `everyday/digital-help`, also `["product/ops"]`; audience `["everyone"]`, level `beginner`, task `["organise"]`.
- **Capabilities:** `executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** None - copied verbatim (`modified: false`).
- **Sandbox:** not required (Class A). Second review: not required.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 1071 | yes |
| `SKILL.md` | 6267 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: A).
- Soft findings: R11 shell-pattern (line 27) flags the optional `npx pm-claude-skills list` catalog search named in the routing method. No code is bundled with this skill and it installs nothing itself, but the human approver may want to confirm that command is acceptable before it is used.
- Domains found: mohitagw15856.github.io (a reference link in `SKILL.md`, not a runtime call)

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; author Mohit Aggarwal credited with a link. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A - no bundled code. |
| D. Dependencies | N/A - none bundled. |
| E. Network | N/A - no network use; the links in the docs are references, not calls. |
| F. Credentials and personal data | Pass | No credential store, key or browser data access; no personal data collected beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A - Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Router for the upstream skill library. The scan R11 shell-pattern hit is the optional `npx pm-claude-skills list` catalog search named in the instructions; no code is bundled and the skill installs nothing itself.

**Human sign-off:** pending (named maintainer required).
