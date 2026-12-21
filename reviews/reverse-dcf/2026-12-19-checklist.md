# Review checklist: `reverse-dcf`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/openminis/minisskills @ `a582ae4d07f719e93ccf21e7258645b72642415b` (path `reverse-dcf`)
- **Content SHA-256:** `abe3710bd05216dd91c4566a5d2c8577812b89cc70757f5ebb867fb22ef9715a` (re-scan of the prepared folder after the fix)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 214 | yes |
| `CHANGES.md` | 11 | yes (created by this review) |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `emweb.securities.eastmoney.com` (a suggested public data source for the financial statements), `zhuanlan.zhihu.com` (reference articles cited as case studies). Both are read through the host's browser tool; nothing is fetched by the skill itself.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | Public data pages are suggested for the browser tool; no fixed service is required and no credentials are used. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "none" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`finance/investment-research` (also: `finance/fpa`)

## Findings disposition and modifications

Modified - see `skills/reverse-dcf/CHANGES.md`: added item 5 under Step 7 (not investment advice, consult a qualified professional). A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Valuation methodology with formulas and spreadsheet-style steps; no code. It is careful about its own limits (terminal-value share, cycle choice, base-year sensitivity) and says the output is a starting point for discussion, not a conclusion. Finance content (R23): added the explicit professional-consult item.

**Human sign-off:** pending (named maintainer required).
