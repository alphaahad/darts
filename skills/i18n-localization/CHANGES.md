# Changes from the original

**Skill:** `i18n-localization`
**Original:** https://alirezarezvani/claude-skills @ `40b19f35dbeb989f87fae219f700cbc7af635a61`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-21 | `scripts/pseudo_localize.py` | RLO/PDF bidi controls are written as `chr(0x202E)`/`chr(0x202C)` instead of literal characters | Same behaviour; the hidden-Unicode scan (R6/T3) flagged the literal characters as a hard failure | Not yet |
