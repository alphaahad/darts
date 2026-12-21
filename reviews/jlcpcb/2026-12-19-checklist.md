# Review checklist: `jlcpcb`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/aklofas/kicad-happy @ `6b9767e19979cdef91631573753b1547efdbeab9` (path `skills/jlcpcb`)
- **Content SHA-256:** `c14709aaf39384062adbf439f072121aeeac77691d02871a66cc9da89f04c11f`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 237 lines | yes |

## Findings disposition

No scanner findings. Instructions only for JLCPCB ordering with KiCad. It references sibling skills (`bom`, `kicad`, `lcsc`, ...) that are not part of this folder - the hosted copy is exactly what was downloaded. Vendor URLs (jlcpcb.com, cart.jlcpcb.com, api.jlcpcb.com) are ordering/documentation links a human follows in a browser; the skill has no code and contacts nothing itself, so network is declared empty. Placing an order spends money: the workflow is a guide, the human places the order.

## Capabilities

Instructions only - reads the user's KiCad project files in the working folder and prepares BOM/CPL files there; no code, no network of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
