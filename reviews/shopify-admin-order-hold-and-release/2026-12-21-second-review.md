# Second review: `shopify-admin-order-hold-and-release`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 204 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 76 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/shopify-admin-order-hold-and-release/2026-12-21-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/shopify-admin-order-hold-and-release` (0 hard failures; 0 hits).

- Risk class: C (agree — puts/releases fulfilment holds on live Shopify orders through the Shopify Admin GraphQL API with the user's authenticated `shopify` CLI session)
- Verdict: APPROVE
- Blockers: none
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 40RTY-ai & Contributors); commit `3862ed1e…` pinned; modified per `CHANGES.md` — line 15 notice and the added confirmation requirement at line 42 (preview: order, current status, action, reason, then explicit user confirmation before any mutation). Content hash matches current folder.
  - Instructions are clean: no override/hide/skip text (R1–R3), no fetch-and-obey (R4), no reviewer-directed text (R5), no hidden/encoded content. Only local, named Shopify CLI/GraphQL operations; no external URLs to follow.
  - Destructive actions declared in `source.json` (`destructive_actions`: place/release holds on live orders, only after explicit confirmation); `dry_run` defaults to `true`; `[DRY RUN]` prefix required when set (line 146). R16 satisfied.
  - Batch scope: `query_filter` can select many orders (e.g. all `tag:fraud-review`) in a single run; Best Practices 3 tells the agent to dry-run first and confirm the count. Preview + explicit confirmation covers the mass-release risk.
  - Capability metadata: `network` (`myshopify.com`, `shopify.com`) right; `filesystem.write: none` matches "Output: none" (no CSV generated); `credentials: []` follows the env-var schema, but the skill acts with the user's logged-in Shopify CLI (`shopify auth login`) — note for the Class C account-use justification. `api_version: "2025-01"` is old relative to the review date; confirm still supported.
  - Cross-reference to `fulfillment-status-digest` (line 203) is not a skill in this repository (dangling, cosmetic).
  - No R23 (not a regulated market), no R24 promotion.
