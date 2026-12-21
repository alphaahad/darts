# Changes

## 2026-12-21

- **SKILL.md** - added an explicit user-confirmation step before executing `collectionReorderProducts` (`dry_run: false`) and a modification notice at the top of the file.
  Why: SAFETY.md R16 - the mutation irreversibly overwrites the collection's custom order, and the original defaulted to `dry_run: false` with only a recommendation to preview.
- **SKILL.md** - Best Practices 3 said `inventory_asc` pushes out-of-stock products to the bottom; it does the opposite (lowest stock first). Changed to `inventory_desc` (the default).
  Why: the original text would lead the agent to apply the wrong order.

The original skill is MIT-licensed; these changes are offered under the same licence.
Original: https://github.com/40rty-ai/shopify-admin-skills/tree/3862ed1e7b026c3a9d018bbfc34cac361f077782/skills/merchandising/shopify-admin-collection-reorganization
