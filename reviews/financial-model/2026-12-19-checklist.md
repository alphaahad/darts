# Review checklist: `financial-model`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/inbharatai/claude-skills @ `02077f8b2c05946a71fa087dee6d614c0b4e4e0d` (path `skills/financial-model`)
- **Content SHA-256:** `8f10fadd74fde9fc471c43751b05ce334d112568c720e8d0608ced57ddd64a78` (re-scan of the prepared folder after the fix)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 67 | yes |
| `CHANGES.md` | 11 | yes (created by this review) |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `github.com` (a link to the upstream collection in the footer - a reference, not a service the skill contacts).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use; the footer link is not contacted by the skill. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "working-folder" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`finance/fpa` (also: `finance/investment-research`, `data/spreadsheets`)

## Findings disposition and modifications

Modified - see `skills/financial-model/CHANGES.md`: added a Professional Boundary section. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Generic financial-modelling instruction skill from the inbharatai collection; markdown only, no scripts. The Dependencies section names python and excel as the environment, with no install commands, so nothing is declared as installed. Finance content (R23): the original had no boundary wording, so a short section says the output is not financial, investment, tax or accounting advice and should be reviewed by a qualified professional.

**Human sign-off:** pending (named maintainer required).
