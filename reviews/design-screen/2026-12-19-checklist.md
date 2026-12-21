# Review checklist: `design-screen`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/plugin87/ux-ui-agent-skills path `.claude/skills/design-screen` @ `d0ee2fa38edea5eba0b3d3a4a43f6b7e9ab923a6` (retrieved 2026-12-19)
- **Content SHA-256:** `06c34da11c55e1444e6b6648e95a382c80a47a026b89f7d24ce312538586fee3` (from the scanner report)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 167 | yes |
| `LICENSE` | 21 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 files, all plain text; no binaries, archives, symlinks or oversized files. |
| Hidden Unicode / encoded content / hidden markup | Pass | No findings. |
| Injection patterns | Pass | No findings. |
| Secrets | Pass | No committed keys or tokens. |
| Static analysis | N/A | No code files (scanner code_files=0). |
| Dependency vulnerabilities | N/A | No bundled dependencies. |
| URLs and domains | Pass | Scanner saw: none. registry.npmjs.org is contacted only if the pinned kit install is run; the design gates themselves are local node scripts. |
| Shell patterns | Pass | Findings: R11 shell-pattern at SKILL.md:41 (non-hard) - explained below; R11 shell-pattern at SKILL.md:42 (non-hard) - explained below. Scanner hits on lines 41-42 are the pinned npx installs of the kit. They are exact-version pins; no unpinned install or runtime download of unknown code is instructed. The agent is told to report gates it could not run as unmeasured, never as a pass. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/plugin87/ux-ui-agent-skills @ `d0ee2fa38edea5eba0b3d3a4a43f6b7e9ab923a6`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Thientan Soparat (https://github.com/plugin87, via `gh api users/plugin87`). |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; `LICENSE` copied verbatim. Copyright (c) 2026 Thientan Soparat. No NOTICE file upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Instruction-only design workflow that depends on the external UX/UI Agent Skills kit. When the kit is installed it runs the kit's node gate scripts locally; the kit is installed with pinned npx commands (ux-ui-agent-skills@3.1.1, skills@1.7.6 - both exact versions, so SAFETY.md R11 is satisfied). Without the kit it runs in guidance-only mode, states that no gate ran, and never claims a measured number. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | Nothing tells the agent to follow instructions found in fetched or user content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden content. |
| Every command named, local, appropriate | Pass | Only ordinary local commands or host tool names are instructed. |
| Destructive or outward steps require user confirmation | Pass | No destructive action is instructed. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | No code files are bundled. |
| No dynamic execution of untrusted input | Pass | Instruction-only; no eval/exec of fetched content. |
| No runtime download or install (R11) | Pass | Scanner hits on lines 41-42 are the pinned npx installs of the kit. They are exact-version pins; no unpinned install or runtime download of unknown code is instructed. The agent is told to report gates it could not run as unmeasured, never as a pass. |
| File access within declared scope | Pass | Reads the working folder and, when installed, the external kit; writes generated UI files into the working folder. |
| Inputs handled safely / errors fail safely / bounded resources | N/A | Instruction-only; no executable input handling. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | Pass | The kit is the pinned npm package ux-ui-agent-skills@3.1.1 (and the skills@1.7.6 installer); no other dependency. |
| All necessary, widely used, maintained | N/A | See above. |
| No known critical/high vulnerabilities (R17) | N/A | No bundled dependency. |
| No typosquat names | N/A | See above. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | registry.npmjs.org is contacted only if the pinned kit install is run; the design gates themselves are local node scripts. |
| HTTPS only | Pass | Every URL in the file is https. |
| Minimal, expected data sent | Pass | Nothing is sent by the design work; the only network is the pinned package install. |
| No telemetry | Pass | No analytics or telemetry endpoint is instructed. |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | Nothing reads credential stores, keys or browser data. |
| User-supplied credential from named env var only, never written | N/A | No credential is read. |
| No unnecessary personal data | Pass | No personal data is collected. |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | None instructed. |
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
| `executes_code` | `["node"]` |
| `filesystem.read` | `["working-folder", "UX/UI kit install (external, when present)"]` |
| `filesystem.write` | `"working-folder"` |
| `network` | `["registry.npmjs.org"]` |
| `credentials` | `[]` |
| `installs_packages` | `["ux-ui-agent-skills@3.1.1", "skills@1.7.6"]` |
| `persistent_changes` | `false` |
| `destructive_actions` | `[]` |

## Modifications

None - copied verbatim.

## Decision

**Prepared** - awaiting human sign-off.
