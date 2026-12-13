# Changes from the original

**Skill:** `pr-writer`
**Original:** https://github.com/getsentry/skills/tree/c6bfe453920f579a497019f3b03e8adbf182c32d/skills/pr-writer @ `c6bfe453920f579a497019f3b03e8adbf182c32d`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `SKILL.md` | Added explicit user confirmation requirement before creating or updating a GitHub PR via `gh pr create` or `gh api -X PATCH` | SAFETY.md R21 | not yet |
| 2026-12-14 | `EVAL.md` | Replaced unpinned `npx @netlify/axis` with `npx --no @netlify/axis` requiring pre-installed pinned package | SAFETY.md R11 | not yet |
| 2026-12-14 | `LICENSE` | Added: copied verbatim from the repository root at the pinned commit | CREDITS.md | not yet |
