# Review checklist: `health-score-monitor`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/guia-matthieu/clawfu-skills @ `4108f5c010ccaa8b5707fa05ca1d888ae167e548` (path `skills/customer-success/health-score-monitor`)
- **Content SHA-256:** `38cb0fe49ccfe55e669b08e5c8a47f6c2b19298d6560ec1ab8debe84a2eb59d8`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 535 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

No scanner findings. Instructions only: a customer-success framework with worked examples. The frontmatter names an `@clawfu/mcp-skills` MCP server as metadata only; the skill never tells the agent to install or call it. It states what the agent does versus what the human decides and lists when to escalate to a human. Sibling skills it mentions (`account-health`, `expansion-signals`, ...) are not part of this folder. The folder LICENSE (MIT, Guia) governs; the author is credited as the upstream owner.

## Capabilities

Instructions only - works from account data the user pastes or supplies in the working folder; no bundled code, no network, no credentials, no installs, no persistent changes, no destructive actions.

## Modifications

None - copied verbatim.
