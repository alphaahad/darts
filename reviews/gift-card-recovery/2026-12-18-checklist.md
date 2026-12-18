# Review checklist: `gift-card-recovery`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/gift-card-recovery`)
- **Content SHA-256:** `ae3958ccb07a7197cefa51ff85b7b20499ac908e1ef3ebee92af9ee5f1230382` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4360 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `mohitagw15856.github.io` (SKILL.md:66)
- Domain note: every domain above is either a static hyperlink in the instructions or text inside the licence; the skill never instructs the agent to contact it, so `network` is declared `[]`.

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; licence allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use by the skill itself. |
| F. Credentials and personal data | Pass | No credential access; only user-supplied documents/figures are handled. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`everyday/shopping` (also: everyday/money) - chosen from the skill's actual content.

## Findings disposition and modifications

None - copied verbatim. `modified: false`, no `CHANGES.md`.

## Notes

Consumer gift-card and store-credit recovery guide. The only URL is a static hyperlink to the upstream project page (SKILL.md:66); the skill never tells the agent to fetch it. No code, no destructive actions.
