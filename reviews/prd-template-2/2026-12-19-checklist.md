# Review checklist: `prd-template-2`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/prd-template`)
- **Content SHA-256:** `7baefe1195c6e2ea397f9f3828391bc35e97ce562c2661aabe84c83243f563f9` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 12767 bytes | yes |
| `SLIM.md` | 1634 bytes | yes |
| `references/success-metrics-guide.md` | 2868 bytes | yes |
| `references/worked-example.md` | 13107 bytes | yes |
| `templates/prd-skeleton.md` | 2220 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings:
- None.
- Domains found: `mohitagw15856.github.io` (SKILL.md:249)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`product/pm` (also: `product/analyst`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/prd-template-2/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line. A top notice was added to each changed file; the licence is unchanged.

## Notes

PRD writing framework, same as the release version plus a SLIM.md variant. Mentions a conditional `professional-brain` script; no code is bundled.
