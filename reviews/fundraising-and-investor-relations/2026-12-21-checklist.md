# Review checklist: `fundraising-and-investor-relations`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/cbrock84/headcount @ `c2566d47fdf7392ca24cc7fb4aee4a7197a0d0e8` (path `plugins/executive/skills/fundraising-and-investor-relations`)
- **Content SHA-256:** `3c4d5e0dc4b2fed0a47307df90d6e7dab71af02ee028596c912b5e092733a0e0`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `references/sources.md` | 43 lines | yes |
| `SKILL.md` | 99 lines | yes |

## Findings disposition

No scanner findings. Advisory guidance on venture fundraising and investor relations. Regulated-adjacent (finance/securities, R23): the skill states in bold that financing terms have legal and tax consequences and to get qualified counsel and an accountant before signing - this satisfies the professional-consultation requirement. `references/sources.md` lists authoritative public sources (eCFR, SEC, Delaware Code, NYSE manual) for the human and agent to read; nothing is fetched by code. The generated `company-context` block reads an optional `.headcount/company.md` profile in the working folder; the HTML comments are build markers, not hidden instructions.

## Capabilities

Instructions only - reads an optional company profile in the working folder; no code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
