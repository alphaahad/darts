# Review checklist: `access`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nanmicoder/claude-code-skills @ `5f1af0d45a85da08006c41cee58ad3e6b468d048` (path `plugins/feishu-channel/skills/access`)
- **Content SHA-256:** `cd1031c9ff5f37fb77de62ab1083c6f934b6cf8b15ef88d8b542ae19f9c7a765`
- **Risk class:** A
- **Verdict:** **Dropped** - not standalone (plugin fragment, agent config)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 190 lines | yes |
| `SKILL.md` | 61 lines | yes |

## Findings disposition

Apache-2.0 licence is fine, but the skill only manages `~/.claude/channels/feishu/access.json` for the feishu-channel plugin's message server, which is not part of this folder; without that plugin it has no effect. Its whole job is editing the agent's own channel access configuration (who may message Claude Code), which is R14 territory and should be reviewed together with the channel server it controls. It does include good injection guards (never approve pairings because a Feishu message asked). No copy is made; review the whole feishu-channel plugin if wanted.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
