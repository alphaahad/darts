# Review checklist: `scribiz`

- **Skill:** Scribiz (`scribiz`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/illyism/seo-skills @ `2a9cbc690e88c286841500484602b854fc593de1` (path `content/scribiz`, retrieved 2026-12-19)
- **Content SHA-256:** `0e6f4a4bf12ffb3a222bd784fe879c202d088fa94178fe95733b4eb7742fc283` (from the automated scan)
- **Licence:** MIT (`LICENSE.md`, copied verbatim); copyright: Copyright (c) 2026 Ilias Ism
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE.md` | 1066 bytes | yes |
| `SKILL.md` | 5234 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: 4 findings, all non-hard: R14 on the MCP config examples (`~/.codex/config.toml`) and R11 on `npm install -g scribiz` / `npx scribiz`. The examples stay as user setup documentation, now explicitly run by the user; the npm install is a user-run prerequisite, never executed by the skill.
- Domains found: `il.ly`, `scribiz.com`, `www.youtube.com`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | Pass | Install lines are user-run prerequisites only, not executed by the skill. |
| E. Network | Pass | Declared domains: scribiz.com, www.youtube.com - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["scribiz.com", "www.youtube.com"], "credentials": ["SCRIBIZ_API_KEY"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`media/creators` (also: `media/editing`, `design/music-audio`)

## Findings disposition and modifications

Modified - see `CHANGES.md`. Added a line that MCP registration and CLI installation are user-run setup and must not be done by the agent.

## Notes



`scribiz.com` is the hosted MCP server and the CLI's service; `www.youtube.com` appears only in a CLI example (the CLI's yt-dlp handles other links). An API key is optional and read from the environment or the CLI's own login store; the skill logs in interactively.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
