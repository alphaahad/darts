# Changes

## 2026-12-21

- **SKILL.md** - added an explicit user-confirmation step before executing
  `discountCodeBasicCreate` mutations (`dry_run: false`) and a modification notice at the
  top of the file.
  Why: SAFETY.md R16/R21 require explicit confirmation before actions with real effect;
  the mutation creates live, redeemable discount codes that cannot be bulk-deleted, and the
  original relied only on the `dry_run` default.

The original skill is MIT-licensed; these changes are offered under the same licence.
Original: https://github.com/40rty-ai/shopify-admin-skills/tree/3862ed1e7b026c3a9d018bbfc34cac361f077782/skills/marketing/shopify-admin-promo-code-bulk-generator
