# Review checklist: `shopify-admin-collection-reorganization`

- **Skill:** Shopify Collection Reorganization (`shopify-admin-collection-reorganization`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/merchandising/shopify-admin-collection-reorganization`, retrieved 2026-12-21)
- **Licence:** MIT; copyright: Copyright (c) 2026 40RTY-ai & Contributors
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** `CHANGES.md` (885 B), `LICENSE` (1080 B), `SKILL.md` (7928 B), `source.json` (2265 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder (`reviews/shopify-admin-collection-reorganization/2026-12-21-scan.json`): 0 hit(s), 0 hard failure(s). No hits; `suggested_min_class: A` reflects no bundled code - the Shopify Admin API use raises it to C.
- **Category (final):** primary `services/retail`, also `business/operations`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "none", "write": "none"}, "network": ["myshopify.com", "shopify.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["overwrites a manual collection's product order via collectionReorderProducts (dry-run preview; explicit user confirmation required before the mutation)"]}`
- **Modifications:** Yes - explicit confirmation before the reorder mutation; corrected sort direction in Best Practices 3; top notice (`modified: true`, `CHANGES.md`). MIT allows the change; changes stay under MIT.
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit recorded; MIT `LICENSE` copied verbatim. |
| B. Instructions | Pass | No override/hide/fetch/reviewer text. The one mutation is destructive (original order unrecoverable) and now requires explicit confirmation (R16); non-MANUAL collections abort. |
| C. Code | N/A | No bundled code; GraphQL operations only. |
| D. Dependencies | N/A | None installed by the skill. |
| E. Network (Class C) | Pass | Shopify CLI/Admin API (`myshopify.com`, `shopify.com`), HTTPS, scopes `read_products`, `write_products`; no telemetry. |
| F. Credentials and personal data | Pass | Auth from the user's Shopify CLI session; no env var; no personal data. |
| G. System integrity | Pass | No persistent changes outside the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | Pending | Class C - sandbox test with network monitoring still to run at sign-off. |
| Credit line | Pass | 40RTY.ai credited with link to the exact commit. |

## Notes

Cluster target role (`services/retail`) kept. No files are written (no CSV output).

**Human sign-off:** pending (named maintainer required).
