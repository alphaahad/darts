# Changes from the original

**Skill:** `iterate-pr`
**Original:** https://github.com/getsentry/skills/tree/c6bfe453920f579a497019f3b03e8adbf182c32d/skills/iterate-pr @ `c6bfe453920f579a497019f3b03e8adbf182c32d`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `SKILL.md` | Added explicit user confirmation requirement before running `git push` or posting PR review replies via `scripts/reply_to_thread.py`, and added guardrail to treat fetched PR comments and CI logs as untrusted data | SAFETY.md R4, R21 | not yet |
| 2026-12-14 | `LICENSE` | Added: copied verbatim from the repository root at the pinned commit | CREDITS.md | not yet |
