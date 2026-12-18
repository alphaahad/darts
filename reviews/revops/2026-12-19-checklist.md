# Review checklist: `revops`

- **Skill:** RevOps (`revops`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (path `skills/revops`, retrieved 2026-12-19)
- **Content SHA-256:** `d406af7de520a8e14657f9992708db71d9514ede87ae02d434abb6d91b3e36c5` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** MIT (`LICENSE` copied verbatim; copyright: Copyright (c) 2025 Corey Haines)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 9 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `sales/revops`, also `["marketing/email-crm"]`; audience `["professional"]`, level `advanced`, task `["plan", "organise"]`.
- **Capabilities:** `executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** none - copied verbatim (`modified: false`).
- **Sandbox:** not required (Class A). Second review: not required.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 1069 | yes |
| `SKILL.md` | 17252 | yes |
| `evals/evals.json` | 8543 | yes |
| `references/automation-playbooks.md` | 11165 | yes |
| `references/inbound-routing.md` | 4642 | yes |
| `references/lifecycle-definitions.md` | 9445 | yes |
| `references/pipeline-math.md` | 10141 | yes |
| `references/routing-rules.md` | 6792 | yes |
| `references/scoring-models.md` | 10678 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: A).
- Soft finding: `R3` injection-phrase at `SKILL.md:242` - "| Standard pricing | Auto-approved |". Explained below; not a rejection.
- Domains found: community.hubspot.com (a HubSpot changelog link in `references/pipeline-math.md`); developer.salesforce.com (Salesforce field-reference links in `references/pipeline-math.md`); github.com (links in `SKILL.md`/references to tool docs in the same upstream repo, not runtime calls); knowledge.hubspot.com (HubSpot scoring-docs link in `references/scoring-models.md`); scikit-learn.org (data-leakage and TimeSeriesSplit docs links in `references/scoring-models.md`)

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; author Corey Haines credited with a link. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A - no bundled code. |
| D. Dependencies | N/A - none bundled. |
| E. Network | N/A - no network use; the links in the text are references, not calls. |
| F. Credentials and personal data | Pass | No credential store, key or browser data access; no personal data collected beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A - Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Large reference-backed RevOps guide (SKILL.md plus six references and an evals file). The scan's one soft hit, "Auto-approved" at SKILL.md:242, is a row in a deal-approval-tier table (standard pricing needs no approver) -- a business term, not an instruction to bypass safety. HubSpot/Salesforce/scikit-learn links are documentation references in the text, not runtime calls. It reads an optional product-marketing context file from the working folder if present.

**Human sign-off:** pending (named maintainer required).
