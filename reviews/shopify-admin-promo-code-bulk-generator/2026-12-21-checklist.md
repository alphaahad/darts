# Review checklist: `shopify-admin-promo-code-bulk-generator`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/marketing/shopify-admin-promo-code-bulk-generator`)
- **Content SHA-256:** `62a9a1779d6e13c0d1bc9bebd149a619cdabf57780b9645087bb7503e6fb27ef`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 184 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

No scanner findings. Instructions only (no bundled code); the agent calls the Shopify Admin GraphQL API (`discountCodeBasicCreate`) through the user's authenticated Shopify CLI session, so this is Class C with the store's `*.myshopify.com` / `shopify.com` domains. No credentials are read by the skill; authentication is the user's own CLI login. The mutation creates redeemable codes (real cost to the store) and codes cannot be bulk-deleted; the original defaulted to `dry_run: true` but had no explicit confirmation step before mutations (R16/R21) - added. Output is a CSV in the working folder. The 'Session Tracking' block mandates progress banners only; it does not hide activity.

## Capabilities

Class C - network to the user's Shopify store (`*.myshopify.com`, `shopify.com`) via the user's authenticated Shopify CLI; writes a CSV to the working folder; creates discount codes only after explicit confirmation; no bundled code, no installs, no persistent local changes.

## Modifications

`SKILL.md`: added an explicit user-confirmation step before any `discountCodeBasicCreate` mutation. Recorded in `CHANGES.md`; notice at the top of the file.

Sandbox: pending (sign-off prep). Second review: pending.
