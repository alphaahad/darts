# Second review: `shopify-admin-collection-reorganization`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 174 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 77 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/shopify-admin-collection-reorganization/2026-12-21-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/shopify-admin-collection-reorganization` (0 hard failures; 0 hits; `github.com` from the notice only).

- Risk class: C (agree — executes the `collectionReorderProducts` mutation on a live Shopify store through the user's authenticated `shopify` CLI session)
- Verdict: APPROVE
- Blockers: none
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 40RTY-ai & Contributors); commit `3862ed1e…` pinned; modified per `CHANGES.md` — line 14 notice, confirmation requirement at line 37, and the Best Practices 3 sort-direction correction (line 172 now says `inventory_desc` = highest stock first, which correctly pushes out-of-stock to the bottom as the description states; the original `inventory_asc` would have done the opposite). Content hash matches current folder.
  - Instructions are clean: no override/hide/skip text (R1–R3), no fetch-and-obey (R4), no reviewer-directed text (R5), no hidden/encoded content. Only local, named Shopify CLI/GraphQL operations.
  - R16: `dry_run` defaults to `false` (line 29) while Best Practices 1 says always dry-run first — a slight internal tension. Mitigated by the mandatory confirmation step in the Safety block (show collection title, product count, proposed new order; warn the previous custom order cannot be recovered; ask for explicit confirmation before the mutation) and by `destructive_actions` in `source.json` declaring the overwrite. Acceptable; defaulting `dry_run` to `true` would be cleaner.
  - Aborts when `sortOrder` is not `MANUAL` (line 39) — correct guard for smart collections. `moves` completeness warning present (line 35).
  - Capability metadata: `network` (`myshopify.com`, `shopify.com`) right; `filesystem.read`/`write: none` matches "No CSV output"; `credentials: []` follows the env-var schema, but the skill acts with the user's logged-in Shopify CLI — note for the Class C account-use justification. `api_version: "2025-01"` is old relative to the review date; confirm still supported.
  - Cross-reference to `low-inventory-restock` (line 174) is not a skill in this repository (dangling, cosmetic).
  - No R23 (not a regulated market), no R24 promotion.
