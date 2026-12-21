# Review checklist: `caption-writer-sms`

- **Skill:** Caption Writer (Social) (`caption-writer-sms`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/blacktwist/social-media-skills @ `4f85b07069983b3b0b9bbe6519fed7017edcce81` (path `skills/caption-writer-sms`, retrieved 2026-12-19)
- **Content SHA-256:** `41cad4b93ba7fbe38d50a13df234e5785c1f4766f956f4e3eccae6b609574457` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2026 Social Media Skills Contributors
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1089 bytes | yes |
| `SKILL.md` | 21516 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: none

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A | No bundled code or external service. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`marketing/social` (also: `media/copywriting`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

Text-only copywriting. It reads an optional `.agents/social-media-context-sms.md` voice file in the working folder. Publishing is mentioned only if the user already has the BlackTwist MCP tools; no endpoint is named and the skill asks before posting, so the core skill is class A.

## Sign-off

Human sign-off: pending (a named maintainer is required).
