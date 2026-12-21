# Second review: `shopify-admin-fulfillment-status-digest`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 176 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 74 | yes |

- Risk class: C (agree with `source.json`; read-only Shopify Admin GraphQL with the user's authenticated CLI session)
- Verdict: REQUEST CHANGES
- Blockers:
  1. The GraphQL query selects `customer { id firstName lastName }` (SKILL.md lines 58–62), but the digest only outputs aggregate age buckets, order names and hold status. Customer names are personal data not needed for the task (checklist F; the same issue was fixed in `shopify-admin-checkout-abandonment-report` in this batch). Remove the `customer` block (and any other unused fields) from the query.
- Notes:
  - Provenance: MIT, pinned commit `3862ed1e7b026c3a9d018bbfc34cac361f077782`, author 40RTY.ai; `LICENSE` matches. `modified: false` with no `CHANGES.md` is consistent.
  - Read-only queries only (`orders`, nested `fulfillmentOrders`), no mutations; `filesystem.write: none`, output inline. `network` `myshopify.com`/`shopify.com` consistent. `credentials: []` is accurate in schema terms (uses CLI login session, noted).
  - Session-tracking "Claude MUST emit" block is output formatting, not an override of the user or safety checks (R1–R3 clean). No hidden content, injection or reviewer text (re-scan: 0 hits).
  - Functional/cleanup notes: workflow step 2 says `holdUntil` but query selects `fulfillAt`; `dry_run` default `false` has no meaning for a read-only skill; `order-hold-and-release` is a plain-text sibling-skill reference outside the folder.
