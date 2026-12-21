# Review checklist: `paper-slides`

- **Skill:** Paper Slides (`paper-slides`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/paper-slides`, retrieved 2026-12-19)
- **Content SHA-256:** `e44027319be72c06807a0f0481040333beb065bc456d93650874e690d75a5730` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2026 wanshuiyin
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1067 bytes | yes |
| `SKILL.md` | 23606 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: 2 findings, non-hard: R11 on `pip install python-pptx` (user-run prerequisite; the skill already skips PPTX export when it is missing).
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

`{"executes_code": ["bash", "python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["replace existing slides after a timestamped backup"]}`

## Category (final)

`design/presentations` (also: `education/researchers`, `engineering/ml-ai`)

## Findings disposition and modifications

Modified - see `CHANGES.md`. Removed the Feishu notification rule that read `~/.claude/feishu.json` and sent messages, and the instruction to write files silently without asking permission.

## Notes



Reviewer calls go to model MCP servers (codex, antigravity, grok, claude-review) that the user has installed; no domain is named, so `network` is empty. The reviewer receives slide text from the user's own paper. LaTeX and Python run locally, and all outputs stay in `slides/` inside the working folder. Existing slides are backed up before being replaced.

It references shared plugin files outside this skill folder (`../shared-references/`, `.aris/`); they are not part of this download, so some phases need the parent plugin.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
