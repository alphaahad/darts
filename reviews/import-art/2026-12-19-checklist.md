# Review checklist: `import-art`

- **Skill:** Import Art (`import-art`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills @ `f43666fb5885981e3a6bda3f40c59d3295124cea` (path `skills/import-art`, retrieved 2026-12-19)
- **Content SHA-256:** `5d215aec3eeb2e93a465150569f365b23a02adfda1954ed8717cd8198cb45b41` (from the automated scan)
- **Licence:** CC0-1.0 (`LICENSE`, copied verbatim); copyright: none stated
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 6556 bytes | yes |
| `SKILL.md` | 6233 bytes | yes |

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
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A | No bundled code or external service. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": false, "filesystem": {"read": "working-folder", "write": ["{audio_root}/artists/{artist}/albums/{genre}/{album}/", "{content_root}/artists/{artist}/albums/{genre}/{album}/"]}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["replace an existing album cover (asks first)"]}`

## Category (final)

`design/music-audio` (also: none)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

The bitwize-music MCP server is a local process; no network endpoint is used. `cp`/`mkdir` are ordinary local commands, and the destination folders come from the user's own `~/.bitwize-music/config.yaml`.

## Sign-off

Human sign-off: pending (a named maintainer is required).
