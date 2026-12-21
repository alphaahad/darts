# Review checklist: `get-started`

- **Skill:** OpenShorts: Long Video to Shorts (`get-started`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mutonby/openshorts @ `3abc54c62d41eb1bcd8738a7b8fe6019c5ce8830` (path `integrations/chatgpt-app/plugin/skills/get-started`, retrieved 2026-12-19)
- **Content SHA-256:** `ec02176d81c3da6963feece778e383fb23b1f1bb57f1498a6b80ced16ffcbae4` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2024 OpenShorts
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1067 bytes | yes |
| `SKILL.md` | 2619 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: none

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | Pass | Declared domains: none named in the skill; the service is reached through the installed MCP/tool - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["publish a clip to a social platform (only when explicitly asked)"]}`

## Category (final)

`design/photo-video` (also: `marketing/social`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

All work happens through the OpenShorts MCP tools (upload, transcribe, render, publish). No endpoint domain is named in the skill, so `network` is empty; the service is reached only through the user's installed MCP server. Publishing happens only when the user explicitly asks, and the skill confirms rights to the source video first. Processing spends the user's OpenShorts minutes.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
