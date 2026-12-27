# Changes from the original

**Skill:** `serverless-modal`
**Original:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep/tree/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/skills/serverless-modal @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-21 | `SKILL.md` | Cleanup (`modal app stop`, `modal volume rm`) now requires the user's explicit confirmation. | SAFETY.md R16: destructive actions need explicit confirmation. | Not yet |
| 2026-12-21 | `SKILL.md` | `pip install modal` now asks for an exact pinned version; the `../shared-references/compute-env-contract.md` reference replaced with plain text. | SAFETY.md R11 (pinned installs) and R9 (no references to files outside the skill). | Not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Removed inline `modal secret create ... KEY=VALUE` examples; updated `executes_code` and `~/.modal.toml` write path | SAFETY.md §5, §8 F | not yet |
