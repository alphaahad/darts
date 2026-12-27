# Changes from the original

**Skill:** `git-workflow`
**Original:** https://github.com/jezweb/claude-skills/tree/1260fa7439b36b18dbf16648ccc7fb44783f6c23/plugins/dev-tools/skills/git-workflow @ `1260fa7439b36b18dbf16648ccc7fb44783f6c23`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-21 | `SKILL.md` | Removed the "Generated with Claude Code" PR-body line; added "Confirm with the user before `git push` / `gh pr create`". | SAFETY.md R24 (no promotional lines) and confirmation before outward-facing actions | not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Added confirmation note for tag pushes; changed `/tmp/extracted.txt` to working-folder `.extracted.tmp`; updated `executes_code` and `destructive_actions`. | Keep writes inside working folder and confirm outward/destructive actions (`SAFETY.md` §5, `R21`). | not yet |
