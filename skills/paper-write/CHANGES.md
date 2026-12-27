# Changes by Darts

Original: https://github.com/wanshuiyin/auto-claude-code-research-in-sleep/tree/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/skills/skills-codex-claude-review/paper-write (MIT, Copyright (c) 2026 wanshuiyin). Our changes are offered under the same licence. The author has not reviewed or endorsed them.

## 2026-12-21

File changed: `SKILL.md` (notice added at the top).

- **No silent actions.** The large-file rule said "Do NOT ask the user for permission — just do it silently." It now says to write in chunks inside `paper/` and tell the user. Why: SAFETY.md R2 (do not hide what the agent is doing).
- **Confirmed deletion.** "Clean stale files" now lists unreferenced section files and deletes them only after the backup exists and the user confirms. Why: R16 (destructive actions need explicit confirmation).

- 2026-12-27 (`SKILL.md`, `source.json`): Converted 10 dangling `../shared-references/` relative links to plain text; updated `executes_code` and `network` — SAFETY.md R9, §5
