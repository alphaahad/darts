# Review checklist: `obsidian`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/taracodlabs/aiden @ `bfb5c6a205acfb84180975d89e9cb4405e39046e` (path `skills/obsidian`)
- **Content SHA-256:** `5ee5ad180011ddb3600e26083f7d6142cd1868a91ffa7a9ba95951d370464990`
- **Risk class:** A
- **Verdict:** **Dropped** - conflicting licences

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 661 lines | yes |
| `skill.json` | 24 lines | yes |
| `SKILL.md` | 115 lines | yes |

## Findings disposition

Conflicting licences: the `LICENSE` file in the folder is AGPL-3.0, `SKILL.md` frontmatter says Apache-2.0, and `skill.json` says MIT. CREDITS.md §2 treats a conflicting licence as unclear - link only until the author clarifies in writing. Content was read in full: Obsidian vault operations through PowerShell file commands (locate the vault, search notes by keyword/tag, read, create notes, find backlinks), writing into a user-specified vault folder. No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
