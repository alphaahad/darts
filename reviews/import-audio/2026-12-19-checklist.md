# Review checklist: `import-audio`

- **Skill:** Import Audio (`import-audio`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills @ `f43666fb5885981e3a6bda3f40c59d3295124cea` (path `skills/import-audio`, retrieved 2026-12-19)
- **Content SHA-256:** `cd0b33541f1233c9b65a158f093b36e6681314ba3192dc23bb3e55012345045f` (from the automated scan)
- **Licence:** CC0-1.0 (`LICENSE`, copied verbatim); copyright: none stated
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 6556 bytes | yes |
| `SKILL.md` | 17474 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: `creativecommons.org`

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

`{"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": ["{audio_root}/artists/{artist}/albums/{genre}/{album}/"]}, "network": ["suno.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["overwrite an existing file at the destination (asks first)"]}`

## Category (final)

`design/music-audio` (also: none)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

Suno access is through the Suno MCP server; the exact media host in the WAV URL is returned at runtime by that server, so `suno.com` is the declared service. Download credits and stem credits are always priced and confirmed before spending. `mv`/`rm` act only on the files the user asked to import, and an existing destination is never overwritten without asking.

It references plugin-level files outside this skill folder (e.g. `reference/suno/mcp-api-mapping.md`, `reference/runtime-compatibility.md`); they are not part of this download, so the skill needs its parent plugin for those parts.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
