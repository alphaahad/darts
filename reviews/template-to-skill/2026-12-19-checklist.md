# Review checklist: `template-to-skill`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/template-to-skill`)
- **Content SHA-256:** `d86957d7ceccad0b27669a7ce14d58b3c07443ae5f6f11619769def1695fe68e` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 5450 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings:
- None.
- Domains found: `mohitagw15856.github.io` (SKILL.md:101)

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

`product/ops` (also: `product/pm`, `business/operations`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/template-to-skill/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line. A top notice was added to each changed file; the licence is unchanged.

## Notes

Meta skill that turns a company template plus examples into a new SKILL.md. No code, no network.
