# Changes

## 2026-12-19

- **SKILL.md** - added an explicit user-confirmation step before executing inventory
  adjustments (`dry_run: false`) and a modification notice at the top of the file.
  Why: SAFETY.md R16 requires destructive actions to need the user's explicit
  confirmation; the original only warned about negative stock and relied on the
  `dry_run` default.

The original skill is MIT-licensed; these changes are offered under the same licence.
Original: https://github.com/40rty-ai/shopify-admin-skills/tree/3862ed1e7b026c3a9d018bbfc34cac361f077782/skills/merchandising/shopify-admin-inventory-transfer-between-locations
