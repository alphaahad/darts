# Review checklist: `pcbway`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/aklofas/kicad-happy @ `6b9767e19979cdef91631573753b1547efdbeab9` (path `skills/pcbway`)
- **Content SHA-256:** `12168b25ae71051f2ebb04a0376038c3e29f80957ed6869f5aca5ded9613cb64`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 181 lines | yes |

## Findings disposition

No scanner findings. Instructions only for PCBWay ordering with KiCad; sibling skills (`bom`, `kicad`, ...) are not in this folder. Vendor URLs (www.pcbway.com, api-partner.pcbway.com) are ordering/documentation links for the human; no code contacts them, so network is empty. Ordering spends money - the human places the order.

## Capabilities

Instructions only - reads the user's KiCad project files in the working folder and prepares BOM/CPL files there; no code, no network of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
