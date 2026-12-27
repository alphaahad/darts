# Changes made by Darts

Original: https://github.com/40rty-ai/shopify-admin-skills/blob/3862ed1e7b026c3a9d018bbfc34cac361f077782/skills/fulfillment-ops/shopify-admin-fulfillment-status-digest/SKILL.md (MIT)

| Date | File | What changed | Why | Offered upstream? |
|---|---|---|---|---|
| 2026-12-27 | `SKILL.md`, `source.json` | Removed unused `customer { id firstName lastName }` fields from the GraphQL query. | Minimise personal data fetched — digest only outputs aggregate age buckets, order names, and hold status (`SAFETY.md` §5). | No |
