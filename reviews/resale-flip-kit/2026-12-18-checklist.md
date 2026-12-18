# Review checklist: `resale-flip-kit`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/resale-flip-kit`)
- **Content SHA-256:** `c06f099ca54b6e938986d688feb32637a0ebef2d3742f8427ade494e52041bfd` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off


## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 5992 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `mohitagw15856.github.io` (SKILL.md:121)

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

`services/retail` (also: `everyday/shopping`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/resale-flip-kit/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line; Replaced wiki-style links to other skills with plain text: `pricing-your-services`; Replaced wiki-style links to other skills with plain text: `late-invoice-escalation`; Replaced wiki-style links to other skills with plain text: `email-triage-system`.
A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Resale listing helper. It declines counterfeits and forbids hiding flaws. Wiki links replaced with plain text; browser promo line removed.
