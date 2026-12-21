# Review checklist: `paid-ads-setup`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jeremybrasher/grokbot-skills path `collections/notfair/skills/paid-ads-setup` @ `b66dd9a8f252338a432f767c69aab9c3cc987715`
- **Content SHA-256:** `a5b0c71509973b60e625bfca80ec3e9dd56af17afa8b2e58fc8a1c1d9a25d2ce` (from the scanner report)
- **Verdict:** Dropped - not copied into the collection
- **Licence found:** none in folder
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 9 | yes |

## Automated scan (SAFETY.md section 9)

Hard failures: 0. Findings: none.

## Reason for dropping

No licence text shipped with the skill (the upstream repository root is Apache-2.0 but no licence file was downloaded into the skill folder), and the SKILL.md is only a pointer to `../../paid-ads/paid-ads-setup/SKILL.md`, a file outside the skill folder that we do not host (SAFETY.md R9). Nothing reviewable could be copied.

The only file read was SKILL.md (9 lines). It contains no workflow of its own, only an instruction to read another file outside the folder.

## Decision

**Dropped** - no files were copied to `skills/`.
