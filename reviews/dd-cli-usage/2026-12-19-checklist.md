# Review checklist: `dd-cli-usage`

- **Skill:** DoorDash CLI Usage (`dd-cli-usage`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/idanbeck/claude-skills @ `f35be40da1e996a2c62274be0a714f2a8cceb2dc` (path `dd-cli-usage`, retrieved 2026-12-19)
- **Licence:** none found
- **Risk class:** A (would be C if licensed - it drives the DoorDash CLI, which places real orders)
- **Verdict:** Dropped - no licence

## Reason

No licence file in the skill folder, and the repository root has no licence either (GitHub's licence API returns 404). With no licence all rights are reserved (CREDITS.md §2): link only, never host. Nothing was copied into `skills/`.

## Files read in full

| File | Size | Read |
|---|---|---|
| `SKILL.md` | 794 bytes | yes |

## Automated scan

- Hard failures: 0; findings: 0. No domains.

## Notes

Very short instruction-only guide to navigating the `dd-cli` command tree with `--help`. A licensed version would be Class C: ordering food or goods from local businesses is an outward-facing, real-world action and would need explicit per-action confirmation and a declared service domain.
