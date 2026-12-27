# Changes from the original

**Skill:** `paper-slides`
**Original:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep/tree/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/skills/paper-slides @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | Removed the Feishu notification rule that read `~/.claude/feishu.json` and sent messages, and the instruction to write files silently without asking permission. | Avoid reading agent configuration outside the working folder and avoid telling the agent to skip confirmation (R14/R2). | not yet |
| 2026-12-21 | `SKILL.md` | Replaced dangling links outside this skill folder with plain text: ../shared-references/reviewer-backends.md | SAFETY.md R9 (no references to files outside the skill) | Not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Removed unpinned `pip install python-pptx` auto-install; added confirmation before backing up/overwriting `slides/`; updated `source.json` capabilities | SAFETY.md R11, R16, §5 | not yet |
