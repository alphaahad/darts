# Review checklist: `shopify-admin-fulfillment-status-digest`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/fulfillment-ops/shopify-admin-fulfillment-status-digest`)
- **Content SHA-256 (as downloaded):** `9897f651581a5277572fe45ba04df79234e8910e67b07501bbf83694772e8edb`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 176 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: none.

No scanner findings. Read-only: two GraphQL queries (`orders`, nested `fulfillmentOrders`) with scope `read_orders`; no mutations despite the generic `dry_run` parameter. Class C because it queries the Shopify Admin API on the user's store (`myshopify.com`, `shopify.com`), as declared for the author's other hosted skills. Authentication is the user's own `shopify auth login` CLI session; no credential is read by the skill. Customer first/last names are fetched but only order numbers and counts are shown in the digest. The “Claude MUST emit” block is a progress-output format, not an override. “Pipe into a Slack notification” is a user suggestion, not an action the skill takes.

## Capabilities

Read-only queries to the user's Shopify store through the user's authenticated Shopify CLI session; declared domains `myshopify.com`, `shopify.com`; no bundled code, no file writes, no credentials read by the skill, no installs, no destructive actions.

## Modifications

None - copied verbatim.

Sandbox: pending (sign-off prep). Second review: pending.
