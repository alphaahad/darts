# Review checklist: `readwise-cli`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 7); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/iusztinpaul/ai-research-os-workshop path `plugins/ai-research-os/skills/readwise-cli` @ `dc6660555266239cd36483cf51b5ab39febacf02` (retrieved 2026-12-19)
- **Content SHA-256:** `198f58f316ac8e68f183dbb899f0042939f3b4827e96dfd587a0a9e8e865e3e0` (from the scanner report) - pins the reviewed upstream content; the hosted copy has the documented modifications
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 236 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 files, all plain text; no binaries, archives, symlinks or oversized files. |
| Hidden Unicode / encoded content / hidden markup | Pass | No findings. |
| Injection patterns | Pass | No findings. |
| Secrets | Pass | No committed keys or tokens. |
| Static analysis | N/A | No code files (scanner code_files=0). |
| Dependency vulnerabilities | Pass | @readwise/cli@0.5.11 (pinned); its own npm dependencies are resolved by npm. |
| URLs and domains | Pass | Scanner saw: example.com, me.com, readwise.io. readwise.io is where the user gets their access token; api.readwise.io is the Readwise API the CLI talks to. No other service is used. |
| Shell patterns | Pass | Findings: R11 shell-pattern at SKILL.md:17 (non-hard) - explained below. Scanner R11 hit was the unpinned `npm install -g @readwise/cli`; pinned to `@readwise/cli@0.5.11` (CHANGES.md). |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/iusztinpaul/ai-research-os-workshop @ `dc6660555266239cd36483cf51b5ab39febacf02`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Paul Iusztin (https://github.com/iusztinpaul, via the GitHub API). |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; `LICENSE` copied verbatim. Copyright (c) 2026 Paul Iusztin, Towards AI Inc. No NOTICE file upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Instruction-only guide to the official Readwise CLI. The CLI is installed from npm at a pinned version and talks to the user's Readwise account; the skill itself has no bundled code, reads no local files and only runs the commands the user asks for. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | Nothing tells the agent to follow instructions found in fetched or user content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden content. |
| Every command named, local, appropriate | Pass | `npm install -g` of the pinned CLI, then the user's own `readwise` commands. |
| Destructive or outward steps require user confirmation | Pass | A confirmation guard for destructive commands (deleting highlights) was added during review. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | No code files are bundled. |
| No dynamic execution of untrusted input | Pass | No eval/exec of fetched content; see above. |
| No runtime download or install (R11) | Pass | Scanner R11 hit was the unpinned `npm install -g @readwise/cli`; pinned to `@readwise/cli@0.5.11` (CHANGES.md). |
| File access within declared scope | Pass | No direct local file access; the CLI reads and writes the user's Readwise library in the cloud. |
| Inputs handled safely / errors fail safely / bounded resources | N/A | Instruction-only; no executable input handling. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | Pass | @readwise/cli@0.5.11 (pinned); its own npm dependencies are resolved by npm. |
| All necessary, widely used, maintained | N/A | See above. |
| No known critical/high vulnerabilities (R17) | N/A | No bundled dependency. |
| No typosquat names | N/A | See above. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | readwise.io is where the user gets their access token; api.readwise.io is the Readwise API the CLI talks to. No other service is used. |
| HTTPS only | Pass | Every URL in the file is https. |
| Minimal, expected data sent | Pass | Only the commands and library content the user asks to send to their Readwise account. |
| No telemetry | Pass | No analytics or telemetry endpoint is instructed. |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | Nothing reads credential stores, keys or browser data. |
| User-supplied credential from named env var only, never written | N/A | The user's Readwise access token is entered by the user and handed to the official CLI (`readwise login-with-token`), which stores it in its own config; the skill never reads environment variables and never writes the token itself. |
| No unnecessary personal data | Pass | No personal data is collected. |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | Nothing beyond the user-requested CLI install and its own login config. |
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
| `network` | `["readwise.io", "api.readwise.io"]` |
| `credentials` | `[]` |
| `installs_packages` | `["@readwise/cli@0.5.11"]` |
| `persistent_changes` | `false` |
| `destructive_actions` | `["delete a highlight (readwise-delete-highlight) after explicit user confirmation"]` |

## Modifications

- `SKILL.md`: pinned the CLI install to `@readwise/cli@0.5.11` (R11) and noted that deleting highlights requires user confirmation. See `CHANGES.md`.

## Decision

**Prepared** - awaiting human sign-off.
