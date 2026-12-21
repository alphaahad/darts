# Review checklist: `scenario-asset-analysis`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/scenario-labs/skills @ `ba5474f9524b504f77834029e88bc6eac863325d` (path `skills/scenario-asset-analysis`)
- **Content SHA-256:** `bb481312b537b564bcf3a7a34b3494f4d68bfaf95d8917c375e4c9794eac739b`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 120 lines | yes |

## Findings disposition

No scanner findings. Instructions for the user's connected Scenario MCP server (tool names such as `asset_analyze`, `asset_detect`, `search`). Every call goes through that MCP connection, which is the user's configuration, and no domain or credential belongs to this skill - so network is empty, as for other MCP-driven skills. The tools bill Scenario credits: the skill tells the agent to run `dry_run: true` estimates first and warns that repeated runs create new billed jobs. github.com appears only as an install link. Published by Scenario Inc., the official maker of the platform (no verified-creator label applied in this batch).

## Capabilities

Instructions only - calls the user's Scenario MCP tools (credit-billed, dry-run estimates first); no bundled code, no network domain of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
