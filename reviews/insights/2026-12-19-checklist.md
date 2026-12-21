# Review checklist: `insights`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/rohitg00/pro-workflow path `skills/insights` @ `489c5ed6b14264380a767b550bad2664ad864014`
- **Content SHA-256:** `9ad57fac86d57c36709cbc8d7614c92779ea780e437b90d6723d059a4e37a3bb` (from the scanner report)
- **Verdict:** Dropped - not copied into the collection
- **Licence found:** none found
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 107 | yes |

## Automated scan (SAFETY.md section 9)

Hard failures: 0. Findings: R14 shell-pattern at SKILL.md:21 (non-hard).

## Reason for dropping

No licence: the skill folder contains only SKILL.md and the upstream repository has no licence file (GitHub reports no SPDX licence). Under CREDITS.md section 2 that is link-only, so nothing was copied.

The only file read was SKILL.md (107 lines). It is an instruction-only session-analytics skill. The scanner hit R14 on line 21 because it reads `.claude/LEARNED.md` / `CLAUDE.md`, which is the agent's own configuration - a second reason it would need changes before hosting. Without a licence we cannot make them.

## Decision

**Dropped** - no files were copied to `skills/`.
