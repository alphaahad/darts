# Review checklist: `flight-disruption-passenger-notice`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/flight-disruption-passenger-notice`)
- **Content SHA-256:** `3442733abae5a4d35e605bb55f84a628ea12b567766736fb638423fcf35b76ca` (from the automated scan; unchanged by the copy)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 3947 bytes | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none
- Domains found: none
- Final re-scan of the prepared folder: 0 hard failure(s), 0 finding(s).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; `LICENSE` copied verbatim; no NOTICE file upstream. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use; the only URLs are text links, not calls. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`services/hospitality` (also: `industry/logistics`, `marketing/pr-comms`)

## Findings disposition and modifications

None - copied verbatim.

## Notes

Airline passenger communications writer. Explicitly treats source material as data, defers entitlements to the customer-rights team, and never gives airworthiness, dispatch or maintenance decisions or states a regulation amount as fact; no code or network use.
