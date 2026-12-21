# Review checklist: `shopify-admin-fulfillment-location-routing`

- **Skill:** Shopify Fulfillment Location Routing (`shopify-admin-fulfillment-location-routing`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/fulfillment-ops/shopify-admin-fulfillment-location-routing`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 40RTY-ai & Contributors`
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1080 B), SKILL.md (6286 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/shopify-admin-fulfillment-location-routing/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); no domains.
- **Category (final):** primary `services/retail`, also: business/operations, industry/logistics.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["shopify.com", "myshopify.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: drives the user's authenticated Shopify CLI session (store domain is user-supplied) to query open fulfillment orders and move them between locations. `dry_run` defaults to true; the Safety section tells the user to verify destination stock before committing, and the workflow emits an auditable per-step log plus a CSV routing log. No credentials are read by the skill itself; no destructive delete operations.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
