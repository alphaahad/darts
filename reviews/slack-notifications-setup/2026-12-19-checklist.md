# Review checklist: `slack-notifications-setup`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/aden-hive/hive path `core/framework/skills/_default_skills/slack-notifications-setup` @ `7a96ac2b50f2d2c4a59c5ebed3ccb93ac88d6868` (retrieved 2026-12-19)
- **Content SHA-256:** `5b6c0835aadd3834471b19d59d129173695a1525e50bd8ba6d945af30d3c6ebc` (from the scanner report)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 225 | yes |
| `LICENSE` | 190 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 files, all plain text; no binaries, archives, symlinks or oversized files. |
| Hidden Unicode / encoded content / hidden markup | Pass | No findings. |
| Injection patterns | Pass | No findings. |
| Secrets | Pass | No committed keys or tokens. |
| Static analysis | N/A | No code files (scanner code_files=0). |
| Dependency vulnerabilities | N/A | No bundled dependencies. |
| URLs and domains | Pass | Scanner saw: api.slack.com, slack.com, www.apache.org. slack.com and api.slack.com are the services the workflow sets up; no other domain is contacted. www.apache.org appears only inside the licence text. |
| Shell patterns | Pass | Findings: none. No npx/curl-to-shell/sudo/rm -rf pattern is instructed. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/aden-hive/hive @ `7a96ac2b50f2d2c4a59c5ebed3ccb93ac88d6868`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Aden (https://github.com/aden-hive, via `gh api users/aden-hive`). |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0; `LICENSE` copied verbatim. Copyright 2024 Aden. No NOTICE file upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Instruction-only Hive workflow that drives the user's own Chrome through the sibling hive.browser-automation skill and calls Slack APIs. It reads Slack bot/app tokens from the browser and stores them through the host's sentinel_setup credential store: user-supplied credentials for the declared Slack service, handled by the host rather than written to disk or logs by the skill. It creates or reuses a Slack app and channel at the user's explicit request. It needs Hive host tools (sentinel_setup, hive-browser, terminal_exec) and the browser-automation skill. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | Nothing tells the agent to follow instructions found in fetched or user content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden content. |
| Every command named, local, appropriate | Pass | Only ordinary local commands or host tool names are instructed. |
| Destructive or outward steps require user confirmation | Pass | App creation, installation and channel creation happen only as the user's requested setup; the skill tells the agent to ask which workspace and to reuse existing apps/channels rather than duplicate them. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | No code files are bundled. |
| No dynamic execution of untrusted input | Pass | Instruction-only; no eval/exec of fetched content. |
| No runtime download or install (R11) | Pass | No unpinned runtime download or install is instructed. |
| File access within declared scope | Pass | No local file access: the work happens in the browser, in Slack, and through host tools. |
| Inputs handled safely / errors fail safely / bounded resources | N/A | Instruction-only; no executable input handling. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | N/A | No packages are installed by the skill; it requires the Hive host and its browser-automation skill. |
| All necessary, widely used, maintained | N/A | See above. |
| No known critical/high vulnerabilities (R17) | N/A | No bundled dependency. |
| No typosquat names | N/A | See above. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | slack.com and api.slack.com are the services the workflow sets up; no other domain is contacted. www.apache.org appears only inside the licence text. |
| HTTPS only | Pass | Every URL in the file is https. |
| Minimal, expected data sent | Pass | The user's own Slack API calls and the tokens they supply; no data goes anywhere else. |
| No telemetry | Pass | No analytics or telemetry endpoint is instructed. |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | The Slack tokens are read from the Slack UI at the user's request, not from a credential store on disk. |
| User-supplied credential from named env var only, never written | N/A | The Slack bot token (xoxb-) and app-level token (xapp-) are user-supplied credentials for the declared Slack service. They are read from the Slack UI and stored via the host's sentinel_setup store; the skill never writes them to disk or logs, and no environment variable is read (hence credentials []). |
| No unnecessary personal data | Pass | No personal data is collected. |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | No local persistent changes. Slack app/channel state changes are the requested external setup, not a change to the user's machine, and the tokens live in the host credential store. |
| No privilege elevation (R15) | Pass | No sudo or admin request. |
| No changes to agent configuration, hooks, permissions, memory | Pass | None instructed. |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | Pending | Sandbox: pending (sign-off prep). |
| Canary files untouched | Pending | Sandbox: pending (sign-off prep). |
| Performs stated task on test prompts | Pending | Sandbox: pending (sign-off prep). |

Sandbox: pending (sign-off prep). Second review: pending.

## Capabilities (declared in source.json)

| Capability | Value |
|---|---|
| `executes_code` | `false` |
| `filesystem.read` | `"none"` |
| `filesystem.write` | `"none"` |
| `network` | `["slack.com", "api.slack.com"]` |
| `credentials` | `[]` |
| `installs_packages` | `[]` |
| `persistent_changes` | `false` |
| `destructive_actions` | `[]` |

## Modifications

None - copied verbatim.

## Decision

**Prepared** - awaiting human sign-off.
