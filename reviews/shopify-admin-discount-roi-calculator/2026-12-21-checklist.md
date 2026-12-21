# Review checklist: `shopify-admin-discount-roi-calculator`

- **Skill:** Shopify Discount ROI Calculator (`shopify-admin-discount-roi-calculator`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/conversion-optimization/shopify-admin-discount-roi-calculator`, retrieved 2026-12-21)
- **Licence:** MIT; copyright: Copyright (c) 2026 40RTY-ai & Contributors
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** `LICENSE` (1080 B), `SKILL.md` (7413 B), `source.json` (2114 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder (`reviews/shopify-admin-discount-roi-calculator/2026-12-21-scan.json`): 0 hit(s), 0 hard failure(s). No hits; `suggested_min_class: A` reflects no bundled code - the Shopify Admin API use raises it to C.
- **Category (final):** primary `services/retail`, also `marketing/performance`, `data/analyst`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["myshopify.com", "shopify.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none (`modified: false`, copied verbatim)
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit recorded; MIT `LICENSE` copied verbatim; author's own repo (same source as earlier approved 40rty skills). |
| B. Instructions | Pass | Read-only: two GraphQL queries, no mutations. The mandatory "Session Tracking" banners are progress output, not concealment or overrides. |
| C. Code | N/A | No bundled code; GraphQL operations only. |
| D. Dependencies | N/A | None installed by the skill. |
| E. Network (Class C) | Pass | Shopify CLI/Admin API on the user's store (`myshopify.com`, `shopify.com`), HTTPS, read scopes `read_orders`, `read_discounts`; no telemetry. |
| F. Credentials and personal data | Pass | Auth comes from the user's Shopify CLI session; no env var read by the skill. Order queries select customer id and order count only - no names, emails or addresses. |
| G. System integrity | Pass | No persistent changes outside the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | Pending | Class C - sandbox test with network monitoring still to run at sign-off. |
| Credit line | Pass | 40RTY.ai credited with link to the exact commit. |

## Notes

Writes `discount_roi_<date>.csv` into the working folder. Cluster target role (`services/food-service`) corrected to `services/retail`.

**Human sign-off:** pending (named maintainer required).
