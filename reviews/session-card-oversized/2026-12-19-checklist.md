# Review checklist: `session-card-oversized`

- **Skill:** Session Card Oversized Fixture (`session-card-oversized`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jame581/godotprompter @ `27fb5b28aadc795f4bc5a1aac2c20ee5406c24ee` (path `scripts/fixtures/session-card-oversized`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the folder, copied nowhere - dropped)
- **Risk class:** A
- **Verdict:** Dropped - not a usable skill

## Reason

This is a test fixture, not a skill: its session-card region is padded past the byte cap precisely because "the validator must reject this". It performs no user task. Nothing was copied into `skills/`.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1083 bytes | yes |
| `SKILL.md` | 4632 bytes | yes |

## Automated scan

- Hard failures: 0; findings: 0.
