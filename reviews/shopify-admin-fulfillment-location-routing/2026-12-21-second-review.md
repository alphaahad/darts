# Second review: `shopify-admin-fulfillment-location-routing`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 178 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 76 | yes |

- Risk class: C (agree with `source.json`; performs GraphQL mutations against Shopify with the user's authenticated CLI session)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT, pinned commit `3862ed1e7b026c3a9d018bbfc34cac361f077782`, author 40RTY.ai; `LICENSE` matches the recorded copyright. `modified: false` with no `CHANGES.md` is consistent.
  - Instructions match the stated purpose. No injection, hidden content or fetch-and-obey instruction (re-scan: 0 hits).
  - The `fulfillmentOrderMove` mutation changes remote fulfillment state, so Class C is appropriate. `dry_run` defaults to `true` and the skill says not to execute mutations in dry-run mode. Recommend making explicit that the agent must ask the user to confirm before any `dry_run: false` run (checklist B outward-facing step).
  - `order_filter` is listed as a parameter but is not used in the workflow/query (functional mismatch only).
  - Declared network `shopify.com` / `myshopify.com` and working-folder CSV write are consistent. `credentials: []` is accurate in schema terms (no env var), though the skill relies on the user's `shopify` CLI login session; noted for the record.
