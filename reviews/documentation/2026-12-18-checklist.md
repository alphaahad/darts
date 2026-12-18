# Review checklist: `documentation`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `engineering/skills/documentation`)
- **Content SHA-256:** `c2943b6e98e06935a30461fd69a85585ede85330c3ec97ec7dbe5cebc2c12789` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 11607 bytes | yes |
| `SKILL.md` | 1507 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none.
- Domains found:
  - `www.apache.org` (LICENSE:4, LICENSE:196) - appears only inside the Apache-2.0 licence text

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; licence allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | Pass | `www.apache.org` appears only in the licence text; the skill contacts nothing. |
| F. Credentials and personal data | Pass | No credential access, no personal-data collection. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no code, no network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`media/technical-writing` (also: `engineering/backend`) - chosen from the skill's actual content.

## Findings disposition and modifications

None - copied verbatim (`modified: false`). The author's browser-run promo link, where present, is kept as the author wrote it and is not contacted by the skill.

## Notes

Apache-2.0: the upstream folder has no NOTICE file, so none is copied. The LICENSE text ends with four lines of unrelated notes appended upstream; it is copied verbatim as required.
