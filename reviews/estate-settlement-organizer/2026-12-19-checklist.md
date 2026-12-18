# Review checklist: `estate-settlement-organizer`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/estate-settlement-organizer`)
- **Content SHA-256:** `d5bb048ecbd82aa8886e56b710095d854b8cd30f1896164229c191caf3a0a7d7` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size (original) | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 6763 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `mohitagw15856.github.io` (author's browser link; removed in our copy)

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

`legal/everyday-legal` (also: `everyday/paperwork`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/estate-settlement-organizer/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line.
A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Single-file instruction skill (markdown only); no code, no network, no destructive actions.
Cross-references a sibling skill (`../digital-legacy-planner`) that is not bundled here; the reference is informational only.
Legal content: the original already states it is not legal advice and names the estate-attorney triggers (R23 wording present).
