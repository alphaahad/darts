# Review checklist: `paper-figure`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/paper-figure`)
- **Content SHA-256:** `b9f357e89ff14aaf2e8514aedbf803efc0c530382f11d398974fc2784196c418`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 325 lines | yes |

## Findings disposition

No scanner findings. Instructions for writing and running local matplotlib scripts and reading experiment data in the working folder. Reviewer slots call the harness's own MCP model tools (`mcp__codex__*`, `mcp__antigravity__*`, ...) - no domain belongs to the skill, so network is empty; those servers are the user's configuration. Reference links (github.com, davidmathlogic.com) are documentation only.

## Capabilities

Instructions only - reads the user's data files in the working folder, writes figure scripts and rendered figures there; no bundled code, no network domain of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
