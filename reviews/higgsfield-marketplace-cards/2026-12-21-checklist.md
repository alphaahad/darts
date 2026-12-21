# Review checklist: `higgsfield-marketplace-cards`

- **Skill:** Higgsfield Marketplace Cards (`higgsfield-marketplace-cards`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/exiao/skills @ `7d2be64a30ac482615c46612e5d1e52d2ec5e0e0` (path `external-services/higgsfield-marketplace-cards`, retrieved 2026-12-21)
- **Licence:** none found
- **Risk class:** C
- **Verdict:** Dropped - no licence (not hosted; link only)
- **Files read in full:** `SKILL.md` (3753 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** original download scan copied to `reviews/higgsfield-marketplace-cards/2026-12-21-scan.json`. One R11 hit: `curl -fsSL .../higgsfield-ai/cli/main/install.sh | sh` - download piped to shell.
- **Capabilities summary:** not declared (not hosted)
- **Modifications:** none (not copied)

## Notes

No licence: no LICENSE in the folder or exiao/skills (GitHub reports none). CREDITS.md §2 - link only. Content read in full: routes requests to the `higgsfield marketplace-cards create` CLI. It would also have failed R11 as written (bootstrap runs an unpinned remote installer via `curl | sh`) and been Class C. No copy made.

**Human sign-off:** pending (named maintainer required).
