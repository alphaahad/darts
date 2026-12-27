# Changes from the original

**Skill:** `review-a-skill`
**Original:** https://github.com/moizibnyousaf/ai-agent-skills @ `6d95c788aa22ce39a4807b9a4c31c758a2036dc6`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | Pinned every `npx ai-agent-skills` command to `ai-agent-skills@4.3.2` | SAFETY.md R11: no unpinned runtime installs. 4.3.2 is the current npm release; the skill's own version 4.1.0 was never published | Not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Required explicit user confirmation before non-dry-run `curate` writes and `curate --remove --yes`; added `npx` to `executes_code`. | Enforce `R16` and `SAFETY.md` §5. | Not yet |
