# Review checklist: `shopify-admin-inventory-transfer-between-locations`

- **Skill:** Shopify Inventory Transfer Between Locations (`shopify-admin-inventory-transfer-between-locations`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/merchandising/shopify-admin-inventory-transfer-between-locations`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 40RTY-ai & Contributors
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 3 (`LICENSE`, `SKILL.md`, `CHANGES.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder: 0 hits, 0 hard failures. `suggested_min_class: A` reflects that no code is bundled; the Shopify service use raises the class to C.
- **Category (final):** primary `business/procurement`, also `services/retail`, `business/operations`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["myshopify.com", "shopify.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["inventory adjustments via inventoryAdjustQuantities (dry-run by default; explicit user confirmation required before mutations)"]}`
- **Modifications:** Yes - added an explicit user-confirmation step before inventory mutations and a top notice (`modified: true`, `CHANGES.md`). MIT allows the change; changes stay under MIT.
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). The mutation is destructive, so it runs dry by default and now requires explicit confirmation (R16). |
| C. Code | N/A | No bundled code; GraphQL operations only. |
| D. Dependencies | N/A | None. |
| E. Network (Class C) | Pass | Shopify CLI/Admin API; `myshopify.com` and `shopify.com` declared, HTTPS only, only store inventory data is exchanged, no telemetry. |
| F. Credentials and personal data | Pass | Auth comes from the user's Shopify CLI session; the skill reads no env var or credential itself; no customer personal data is requested. |
| G. System integrity | Pass | No persistent changes; no privilege elevation; no agent-config changes. |
| H. Behaviour | Pending | Class C - sandbox test with network monitoring still to run at sign-off. |
| Credit line | Pass | 40RTY.ai credited with a link to the exact reviewed commit. |

## Notes

The only inventory mutation is `inventoryAdjustQuantities`; the dry-run default and the added confirmation line are the guard. The CSV output is written to the working folder. The store domain is user-supplied, so the exact host varies per user; the service domains are the declared ones.

**Human sign-off:** pending (named maintainer required).
