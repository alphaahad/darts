# Review checklist: `shopify-admin-order-hold-and-release`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/fulfillment-ops/shopify-admin-order-hold-and-release`)
- **Content SHA-256 (as downloaded):** `7659ab98b3da118f4d2819a8c2f1a9aa79145495a51ae728163723237f30bb70`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 200 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: none.

No scanner findings. Shopify Admin GraphQL: one `orders` query and the `fulfillmentOrderHold` / `fulfillmentOrderReleaseHold` mutations (scopes `read_orders`, `write_merchant_managed_fulfillment_orders`). Holding or releasing live orders changes what the warehouse ships; the original defaulted `dry_run` to false and only recommended a dry run, so an explicit confirmation step was added (R16), matching the fix on the author's hosted `shopify-admin-inventory-transfer-between-locations`. Class C: `myshopify.com`, `shopify.com`; authentication is the user's own Shopify CLI session, so no credential is read by the skill. The “Claude MUST emit” block is a progress-output format.

## Capabilities

Queries and changes fulfilment-hold status on the user's Shopify store through the user's authenticated Shopify CLI session; declared domains `myshopify.com`, `shopify.com`; no bundled code, no file writes, no credentials read by the skill, no installs; holds/releases need explicit confirmation.

## Modifications

Added an explicit user-confirmation step (preview the affected fulfilment orders, then confirm) before any hold or release mutation. Recorded in `CHANGES.md`; a “Modified by Darts” notice was added at the top of `SKILL.md`.

Sandbox: pending (sign-off prep). Second review: pending.
