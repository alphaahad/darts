# Review checklist: `zergbnb-skill`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant (AI first pass, batch 012 cluster 11)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/idanbeck/claude-skills @ `f35be40da1e996a2c62274be0a714f2a8cceb2dc` (path `zergbnb-skill`, retrieved 2026-12-19)
- **Content SHA-256:** `ecde59f38dd6969ebd6afa1fe81ea55cc39d2a62d5bfc1ee7cd18c46e6351075`
- **Risk class:** C
- **Verdict:** **Dropped** - no licence

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 137 | yes |

## Findings disposition

- Licence: **none found.** No licence file in the skill folder or anywhere in the repository tree, no README licence statement, and the GitHub API reports `license: null`. All rights reserved: link only, not hosted.
- Content: instructions only, but drives a real booking CLI (`npm run cli`) against zergbnb.com: searches, quotes, books and cancels reservations, manages host properties and can charge real cards with `admin set-mode live`. It plans destructive actions by default and asks for confirmation.
- Would be Class C (networked: zergbnb.com, `ZERGBNB_TOKEN` credential, payment actions). Not a safety rejection - it is a provenance/licence drop.
- Scan findings: none (0 hard failures).

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
