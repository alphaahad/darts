# Review checklist: `shopify-admin-payout-reconciliation`

- **Skill:** Shopify Payout Reconciliation (`shopify-admin-payout-reconciliation`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/40rty-ai/shopify-admin-skills @ `3862ed1e7b026c3a9d018bbfc34cac361f077782` (path `skills/finance/shopify-admin-payout-reconciliation`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 40RTY-ai & Contributors
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1080 B); SKILL.md (8185 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/shopify-admin-payout-reconciliation/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings)
- **Category (final):** primary `finance/accounting`, also `['business/operations']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["shopify.com", "myshopify.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Added a professional-boundary note under Safety (bookkeeping support, not accounting, tax or legal advice; have a qualified accountant review flagged discrepancies). Changed files: `SKILL.md`; recorded in `CHANGES.md`, notice at the top of each changed file.
- **Safety notes:** Class C: read-only Shopify Admin GraphQL through the user's authenticated Shopify CLI session; `shopify.com` and `myshopify.com` declared. The skill reads no credential itself and performs no mutations. Finance is a regulated market, so the R23 boundary was added.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
