# Review checklist: `music-video`

- **Skill:** Music Video (`music-video`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills @ `f43666fb5885981e3a6bda3f40c59d3295124cea` (path `skills/music-video`, retrieved 2026-12-19)
- **Content SHA-256:** `da6d9170d3a08318519339e26147b31177beec2562aea0f30464bdcd587e5933` (from the automated scan)
- **Licence:** CC0-1.0 (`LICENSE`, copied verbatim); copyright: none stated
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 6556 bytes | yes |
| `SKILL.md` | 19626 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: `creativecommons.org`, `suno.com`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; CC0-1.0 allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | Pass | Declared domains: suno.com - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": ["{audio_root}/artists/{artist}/albums/{genre}/{album}/"]}, "network": ["suno.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["replace an existing music video (asks first)"]}`

## Category (final)

`design/music-audio` (also: `design/motion`, `design/photo-video`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

Every paid call is dry-run priced, stated, and waits for a go-ahead; idempotency keys prevent double charges. Suno is reached through its MCP server. `ffmpeg` is optional and only listed as a user prerequisite (`brew`/`apt`), never installed by the skill.

It references plugin-level files outside this skill folder (e.g. `reference/suno/mcp-api-mapping.md`); they are not part of this download, so the skill needs its parent plugin for those parts.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
