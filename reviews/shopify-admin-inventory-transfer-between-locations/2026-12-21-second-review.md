# Second review: `shopify-admin-inventory-transfer-between-locations`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 201 | yes |
| `CHANGES.md` | 12 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 78 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/shopify-admin-inventory-transfer-between-locations/2026-12-19-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/shopify-admin-inventory-transfer-between-locations` (0 hard failures; 0 hits).

- Risk class: C (agree — performs Shopify Admin GraphQL mutations on live inventory with the user's authenticated `shopify` CLI session)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 40RTY-ai & Contributors); commit `3862ed1e…` pinned; modified per `CHANGES.md` (confirmed: line 15 notice + confirmation step at line 40). Content hash matches the scan run on the current folder.
  - Instructions are clean: no override/hide/skip text (R1–R3), no fetch-and-obey (R4), no reviewer-directed text (R5), no hidden/encoded content. Uses agent-side Shopify CLI/GraphQL only; no external URLs to follow.
  - Destructive action declared: paired `inventoryAdjustQuantities` (decrement source, increment destination). `dry_run` defaults to `true`; the added Safety note requires the planned per-SKU adjustments to be shown and the user to confirm explicitly before any mutation (R16 satisfied).
  - **Instruction inconsistency to fix (non-blocking):** Workflow step 3 (line 52) says "Warn if not but proceed if `dry_run: false`" when available stock is insufficient, while the Error Handling table (line 195) says "abort SKU if `dry_run: false`". Both cannot hold; the first could drive source stock negative. The confirmation step mitigates it because the user sees the plan, but the text should be made consistent (abort, or require a second explicit confirmation).
  - Capability metadata: `network` (`myshopify.com`, `shopify.com`) and `destructive_actions` are right. `credentials: []` follows the env-var schema, but the skill acts with the user's logged-in Shopify CLI session — worth a written justification in the review record (Class C requires justification per domain and account use). CSV output is written to the working folder, matching `filesystem.write: working-folder`.
  - `api_version: "2025-01"` is nearly two years old relative to the review date; confirm the pinned version is still supported by the Shopify Admin API before publishing.
  - Cross-reference to `multi-location-inventory-audit` (line 201) is not a skill in this repository (dangling reference, cosmetic).
  - No R23 (not a regulated market), no R24 promotion.
