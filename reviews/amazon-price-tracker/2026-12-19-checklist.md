# Review checklist: `amazon-price-tracker`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 (AI first pass, batch 012 cluster 5)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nexscope-ai/amazon-skills @ `2bcb8cb019cfac6a1e420b11f86209df5ea47686`
- **Content SHA-256:** `01cf842b28e8bbe21c274cf0c5f9453899fee2c12a7d5970cac780c399781bf1` (prepared version, after the fix below)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` (upstream) | 400 | yes |
| `SKILL.md` (prepared) | 396 | yes |
| `LICENSE` | 21 | yes |

## Findings disposition

- Automated scan (upstream): 0 hard failures, 1 non-hard finding - R11 shell-pattern `npx skills add ...` in the Installation section. **Fixed** by removing that block; the prepared version rescans with 0 hits.
- R1-R5: none.
- R6-R7: none.
- Commands: none after the fix. The rest is a report template and strategy framework.
- Network: none declared. `www.nexscope.ai` links in the Integration section are author attribution/marketing, not fetched by the skill and not part of the report template; the referral parameter is noted for the maintainer but no promotion is inserted into the user's output.
- Credentials/personal data: none.
- R23: n/a - e-commerce pricing strategy, not regulated financial advice (it does not present itself as one).
- Honesty: the skill is a framework/template; its "Limitations without automation" section says price monitoring is manual without tooling, which matches what it does.

## Capabilities

`executes_code: false` · filesystem read `none`, write `none` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

Yes (`modified: true`, `changes_file: CHANGES.md`): removed the upstream Installation block (R11). Notice added at the top of `SKILL.md`.
