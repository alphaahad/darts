# Review checklist: `write-post`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/iusztinpaul/designing-real-world-ai-agents-workshop @ `ea4f6e949f66a3535e54ed02f345e2ec64b2176e` (path `.agents/skills/write-post`)
- **Content SHA-256:** `25135ca183cb8231d711365e2dea8f75b5dfaaec4edd81da17ac123e62e44dcd`
- **Verdict:** Dropped (not copied into `skills/`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 51 lines | yes |

## Findings disposition

- Not self-contained: it needs the workshop's own linkedin-writer MCP server and tells the agent to read and follow WORKFLOW_INSTRUCTIONS from src/writing/routers/prompts.py in the workshop repo. Outside that repo it does nothing, and its real behaviour and capabilities live in code we cannot review (R19 / capability declaration impossible). MIT, so it could be linked.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

Not declared (not hosted).

## Modifications

None.
