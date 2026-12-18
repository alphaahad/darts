# Review checklist: `paywalls`

- **Skill:** Paywall and Upgrade CRO (`paywalls`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (path `skills/paywalls`, retrieved 2026-12-19)
- **Content SHA-256:** `c13b8f0b580b4055104bd26a7aa04e85ff5fb0a6d4ffa97cc177a81fb529592f` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** MIT (`LICENSE` copied verbatim; copyright: Copyright (c) 2025 Corey Haines)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 5 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `marketing/growth`, also `["product/design"]`; audience `["professional"]`, level `intermediate`, task `["plan", "write"]`.
- **Capabilities:** `executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** None - copied verbatim (`modified: false`).
- **Sandbox:** not required (Class A). Second review: not required.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 1069 | yes |
| `SKILL.md` | 5855 | yes |
| `evals/evals.json` | 8160 | yes |
| `references/experiments.md` | 5801 | yes |
| `references/mobile-subscription-paywalls.md` | 5387 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: A).
- Soft findings: none.
- Domains found: none.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; author Corey Haines credited with a link. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A - no bundled code. |
| D. Dependencies | N/A - none bundled. |
| E. Network | N/A - no network use; the links in the docs are references, not calls. |
| F. Credentials and personal data | Pass | No credential store, key or browser data access; no personal data collected beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A - Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Marketing CRO guide. It may read an optional working-folder context file (`.agents/product-marketing.md`) that the user owns. No code, no network.

**Human sign-off:** pending (named maintainer required).
