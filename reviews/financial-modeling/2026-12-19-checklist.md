# Review checklist: `financial-modeling`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/claude-office-skills/skills @ `9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11` (path `financial-modeling`)
- **Content SHA-256:** `cb3ba61ee174c5fa71b6cc8ee4c42532290716315907221539f8e5581dc432f4` (re-scan of the prepared folder after the fix)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 323 | yes |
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
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "working-folder" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`finance/fpa` (also: `finance/accounting`)

## Findings disposition and modifications

Modified - see `skills/financial-modeling/CHANGES.md`: added one Limitations line naming the professional review. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Three-statement modelling reference with formulas and output templates; no code. The original already said it cannot provide accounting advice or replace professional financial analysis; the added line makes the R23 boundary explicit (not financial or accounting advice - have a qualified professional review before a decision or filing).

**Human sign-off:** pending (named maintainer required).
