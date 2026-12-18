# Review checklist: `release-day-countdown`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/release-day-countdown`)
- **Content SHA-256:** `1c6b21448f770d3db766547ea1b636d8188b4b414c0224c9ef2c98a7056b661f` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off


## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 6751 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `mohitagw15856.github.io` (SKILL.md:134)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`design/music-audio` (also: `marketing/content`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/release-day-countdown/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line; Replaced wiki-style links to other skills with plain text: `press-kit-epk`; Replaced wiki-style links to other skills with plain text: `band-agreement`; Replaced wiki-style links to other skills with plain text: `clip-factory`; Replaced wiki-style links to other skills with plain text: `content-calendar`.
A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Music release planning. Wiki links to sibling skills replaced with plain text; browser promo line removed. Platform-specific numbers stay flagged as check-current.
