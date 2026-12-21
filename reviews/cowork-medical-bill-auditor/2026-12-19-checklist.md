# Review checklist: `cowork-medical-bill-auditor`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `cowork-medical-bill-auditor`)
- **Content SHA-256:** `d1053c66c0879c1c523d519dc29ed5af15f50d81f22c1b78b699d1eae96e577e` (re-scan of the prepared folder after the fix)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 34 | yes |
| `CHANGES.md` | 11 | yes (created by this review) |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: none.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | Web search is available through the host's search tool; no fixed service is declared. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "working-folder" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`health/patients` (also: `everyday/paperwork`)

## Findings disposition and modifications

Modified - see `skills/cowork-medical-bill-auditor/CHANGES.md`: expanded the not-advice sentence to say when to consult. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Reads provider bills and EOBs from a folder and writes an audit report and dispute drafts. It does not interpret medical necessity, treats everything as sensitive health information, and keeps specifics in report files rather than console output. Health content (R23): the original said it was not medical or legal advice; it now also says to ask a clinician for medical questions and a patient advocate or attorney for legal questions about a dispute.

**Human sign-off:** pending (named maintainer required).
