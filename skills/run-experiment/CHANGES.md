# Changes from the original

**Skill:** `run-experiment`
**Original:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep/tree/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/skills/run-experiment @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-21 | `SKILL.md` | Removed Step 6 (Feishu notification that read `~/.claude/feishu.json` and sent messages); renumbered the next step. | SAFETY.md R14/R12/R21: no reading of agent configuration outside the working folder and no messages sent without confirmation. | Not yet |
| 2026-12-21 | `SKILL.md` | Added explicit user confirmation before git push code sync, before destroying a Vast.ai instance, and before Modal runs; reworded the automatic lifecycle text. | SAFETY.md R16/R21: destructive and money-spending actions need explicit confirmation. | Not yet |
| 2026-12-21 | `SKILL.md` | W&B API key now comes only from `WANDB_API_KEY` or the user's own `wandb login`, not from `CLAUDE.md` or a command line. | SAFETY.md checklist F: credentials read from a named environment variable, never written to files or logs. | Not yet |
| 2026-12-21 | `SKILL.md` | Setup notes now ask for pinned `vastai` and `modal` versions; two `../shared-references/compute-env-contract.md` references replaced with plain text. | SAFETY.md R11 (pinned installs) and R9 (no references to files outside the skill). | Not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Required pinned package installs and removed inline `vastai set api-key YOUR_KEY`; updated `executes_code` | SAFETY.md R11, R13, §5 | not yet |
