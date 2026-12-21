# Review checklist: `update-installed-skills`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/moizibnyousaf/ai-agent-skills path `skills/update-installed-skills` @ `6d95c788aa22ce39a4807b9a4c31c758a2036dc6`
- **Content SHA-256:** `1aaf7b211827de3047251492f8743e0df2ca937872afed99c87177526af493ec` (from the scanner report)
- **Verdict:** Dropped - not copied into the collection
- **Licence found:** MIT
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 57 | yes |

## Automated scan (SAFETY.md section 9)

Hard failures: 0. Findings: R11 shell-pattern at SKILL.md:17 (non-hard); R11 shell-pattern at SKILL.md:26 (non-hard); R11 shell-pattern at SKILL.md:32 (non-hard); R11 shell-pattern at SKILL.md:38 (non-hard); R11 shell-pattern at SKILL.md:44 (non-hard); R11 shell-pattern at SKILL.md:50 (non-hard).

## Reason for dropping

Runs unpinned `npx ai-agent-skills ...` commands (SAFETY.md R11) that update and overwrite the agent's installed skills, i.e. persistent changes to the agent's own instruction set outside the working folder (R14). The scanner flagged all six npx lines.

Read SKILL.md (57 lines) and LICENSE (MIT, Abdul Moiz Shahzad). The guardrails include dry-run, but the whole purpose is rewriting installed skills, and the tool version is not pinned.

## Decision

**Dropped** - no files were copied to `skills/`.
