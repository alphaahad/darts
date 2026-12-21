# Review checklist: `zergdesk-cli`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/idanbeck/claude-skills @ `f35be40da1e996a2c62274be0a714f2a8cceb2dc` (path `zergdesk-cli`)
- **Content SHA-256:** `660461c90c2e67a7ef3c4260d30ad64b9b4ae9805b17a8857bfa92c87e8532d4`
- **Risk class:** C
- **Verdict:** **Dropped** - no licence

## Files read

| File | Size | Read in full |
|---|---|---|
| `SKILL.md` | 191 lines | yes |

## Findings disposition

No licence found: no LICENSE in the skill folder or the downloaded repository root, and the frontmatter declares none. CREDITS.md section 2: link only. Content was read in full: the ZergDesk CRM CLI (`npm install --global` of a vendor tarball, `ZDESK_API_TOKEN`, zergdesk.com) plus a "Local setup (this machine)" section tied to the author's own Obsidian vault and sync script - would have been Class C and needed that machine-specific section removed. No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
