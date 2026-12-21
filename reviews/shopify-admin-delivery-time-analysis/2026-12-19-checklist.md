# Review checklist: `shopify-admin-delivery-time-analysis`

- **Skill:** Shopify Delivery Time Analysis (`shopify-admin-delivery-time-analysis`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/fulfillment-ops/shopify-admin-delivery-time-analysis`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 40RTY-ai & Contributors
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures. `suggested_min_class: A` reflects that no code is bundled; the Shopify service use raises the class to C.
- **Category (final):** primary `industry/logistics`, also `data/analyst`, `services/retail`. Target role corrected from data/scientist: it is a read-only operational report, not model building.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["myshopify.com", "shopify.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). Read-only: no mutations. |
| C. Code | N/A | No bundled code; GraphQL queries only. |
| D. Dependencies | N/A | None. |
| E. Network (Class C) | Pass | Shopify CLI/Admin API; `myshopify.com` and `shopify.com` declared, HTTPS only, only order/fulfilment data is read, no telemetry. |
| F. Credentials and personal data | Pass | Auth comes from the user's Shopify CLI session; the skill reads no env var or credential itself. Order data stays in the working folder CSV. |
| G. System integrity | Pass | No persistent changes; no privilege elevation; no agent-config changes. |
| H. Behaviour | Pending | Class C - sandbox test with network monitoring still to run at sign-off. |
| Credit line | Pass | 40RTY.ai credited with a link to the exact reviewed commit. |

## Notes

The only file written is the CSV report in the working folder. The store domain is user-supplied, so the exact host varies per user; the service domains are the declared ones.

**Human sign-off:** pending (named maintainer required).
