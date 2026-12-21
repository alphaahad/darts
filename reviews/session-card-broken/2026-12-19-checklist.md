# Review checklist: `session-card-broken`

- **Skill:** Session Card Broken Fixture (`session-card-broken`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jame581/godotprompter @ `27fb5b28aadc795f4bc5a1aac2c20ee5406c24ee` (path `scripts/fixtures/session-card-broken`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the folder, copied nowhere - dropped)
- **Risk class:** A
- **Verdict:** Dropped - not a usable skill

## Reason

This is a test fixture, not a skill: its own description says the session-card region is empty and "the validator must reject this". It exists to exercise a validator in the upstream repository, performs no user task, and would only confuse someone who installed it. Nothing was copied into `skills/`.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1083 bytes | yes |
| `SKILL.md` | 364 bytes | yes |

## Automated scan

- Hard failures: 0; findings: 0.
