# Review checklist: `transcription-to-content`

- **Skill:** Transcription to Content (`transcription-to-content`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/guia-matthieu/clawfu-skills @ `4108f5c010ccaa8b5707fa05ca1d888ae167e548` (path `skills/audio/transcription-to-content`, retrieved 2026-12-19)
- **Content SHA-256:** `328b33918c4b33afcfec3762432d6a0cd5799e0501d8e710c45febbc24da2e74` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2026 Guia
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1061 bytes | yes |
| `SKILL.md` | 18924 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: `airtable.com`, `notion.so`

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

`marketing/content` (also: `media/copywriting`, `marketing/social`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

Pure text guidance: templates, examples and checklists. The only URLs are illustrative links in example show notes (notion.so, airtable.com), not endpoints the skill contacts. The upstream repository is archived (no known security issues; the skill is static markdown).

## Sign-off

Human sign-off: pending (a named maintainer is required).
