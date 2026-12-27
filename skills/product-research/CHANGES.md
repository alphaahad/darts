# Changes to product-research

Date: 2026-12-14

- Updated scripts/config_loader.py and scripts/onboard.py to default --scope / write_config to project (./.research-ops/) instead of ~/.config/research-ops/ (R13).
- Added LICENSE from upstream repository.

## 2026-12-27 (Darts)

- `scripts/config_loader.py`: made `~/.config/research-ops/` reads and global-scope writes opt-in via `RESEARCH_OPS_GLOBAL_CONFIG=1`; default remains working-folder `.research-ops/` (SAFETY.md R13). `scripts/onboard.py --scope global` now inherits the same opt-in guard. Aligned `source.json:capabilities.filesystem` accordingly.

- 2026-12-28 (`SKILL.md`): Converted dangling out-of-folder relative markdown links to plain text — SAFETY.md R9
