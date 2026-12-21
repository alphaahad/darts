# Second review: `shopify-admin-discount-roi-calculator`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 192 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 75 | yes |

- Risk class: C (agree with `source.json`; read-only Shopify Admin GraphQL with the user's authenticated CLI session)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT, pinned commit `3862ed1e7b026c3a9d018bbfc34cac361f077782`, author 40RTY.ai; `LICENSE` matches. `modified: false` with no `CHANGES.md` is consistent.
  - Read-only queries (`discountNodes`, `orders`), no mutations. CSV write to working folder matches `filesystem.write: working-folder`; network `myshopify.com`/`shopify.com` matches. `executes_code: false` is consistent (no shell/curl commands are given). `credentials: []` omits the CLI login session as with sibling skills (schema note).
  - Customer `numberOfOrders` is needed to compute new-customer share; `customer.id` is not strictly needed and could be dropped as a minimisation courtesy, but the data is used to classify customers and is not exfiltrated. No hidden content, injection or reviewer text (re-scan: 0 hits).
  - Functional/accuracy issues to fix (not safety): workflow step 1 mentions `usageCount` but the GraphQL query selects `asyncUsageCount` (and not `usageCount`); Best Practices says "ROI < 100% cost more than they generate" which is wrong under the stated formula `(revenue - discount_cost) / discount_cost × 100` (cost exceeds revenue only when ROI < 0%).
  - Sibling skill names (`discount-hygiene-cleanup`, `discount-ab-analysis`) are plain-text references outside the folder. R23 not applicable (retail/analytics, not a regulated finance market).
