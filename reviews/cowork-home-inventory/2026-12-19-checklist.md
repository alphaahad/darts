# Review checklist: `cowork-home-inventory`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `cowork-home-inventory`)
- **Content SHA-256:** `169325af08058d2995e2674b8322c1101f8f3376cc218140d2ad685765eba7d7` (re-scan of the prepared folder after the fix)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 38 | yes |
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
| E. Network | N/A | Web search is used only for replacement-cost lookups through the host's search tool; no fixed service is declared. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "working-folder" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`everyday/home` (also: `finance/insurance`)

## Findings disposition and modifications

Modified - see `skills/cowork-home-inventory/CHANGES.md`: added one insurance-boundary rule. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Cowork-style workflow that reads photos and receipts from a folder and writes an inventory CSV/Markdown plus a gap list. It explicitly avoids cataloguing people or documents with account numbers, labels estimates versus documented values, and keeps the inventory local. Insurance content (R23): added the boundary rule (documentation support, not insurance advice or an appraisal - confirm with the insurer or a licensed agent/adjuster).

**Human sign-off:** pending (named maintainer required).
