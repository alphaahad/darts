# Review checklist: `skill-builder`

- **Skill:** Skill Builder (`skill-builder`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/yusufkaraaslan/skill_seekers @ `64140df0668dc5bfe2409ae68b74701248247c99` (path `distribution/claude-plugin/skills/skill-builder`, retrieved 2026-12-19)
- **Content SHA-256:** `fc848d68b4ee688186c9e0b6c845cfbdf5638d23440445a792e0040e9a38ba4e` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2025 Yusuf Karaaslan
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1072 bytes | yes |
| `SKILL.md` | 4447 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: 3 findings, non-hard: R11 on `pip install "skill-seekers[mcp]"` and `pip install skill-seekers` (user-run prerequisites), and R14 on the note that the plugin's `.mcp.json` starts the server. The added line makes clear the agent does not edit MCP configuration.
- Domains found: none

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | Pass | Install lines are user-run prerequisites only, not executed by the skill. |
| E. Network | Pass | Declared domains: none named in the skill; the service is reached through the installed MCP/tool - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`engineering/ml-ai` (also: none)

## Findings disposition and modifications

Modified - see `CHANGES.md`. Added a line that package installation and MCP registration are user-run setup, not agent actions.

## Notes



The Skill Seekers MCP server/scraper runs locally and contacts whatever documentation, repository or media URL the user asks it to process; no fixed domain is bundled, so `network` is empty and the source is always user-chosen. Exports go to the working folder.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
