# Changes from the original

**Skill:** `cloud-uploader`
**Original:** https://github.com/bitwize-music-studio/claude-ai-music-skills/tree/f43666fb5885981e3a6bda3f40c59d3295124cea/skills/cloud-uploader @ `f43666fb5885981e3a6bda3f40c59d3295124cea`
**Original licence:** CC0-1.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | Replaced `cat ~/.bitwize-music/config.yaml | grep -A 20 "cloud:"` with a grep limited to `enabled`, `provider` and `bucket`, plus a warning never to print keys. | The old command displayed the cloud access key and secret key (R13). | not yet |
