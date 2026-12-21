# Review checklist: `woocommerce-dev-cycle`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/secondsky/claude-skills @ `2f4f79f84d87bb52fa492874e2584be67ad04196` (path `plugins/woocommerce-dev-cycle/skills/woocommerce-dev-cycle`)
- **Content SHA-256:** `c008051fdc61dcb5d8e4db062f2455f62906b8bdc41437461642e8311e89637f`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 38 lines | yes |

## Findings disposition

No scanner findings. Instructions only; `pnpm run test:php:env`, `pnpm run lint:*` are ordinary local project scripts. Four companion files it points to (running-tests.md, code-quality.md, php-linting-patterns.md, markdown-linting.md) are not in this folder as downloaded - the hosted copy is exactly what was retrieved; expansion can be requested from upstream later.

## Capabilities

Instructions only - reads and edits the user's WooCommerce project in the working folder, runs its local test/lint scripts; no bundled code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
