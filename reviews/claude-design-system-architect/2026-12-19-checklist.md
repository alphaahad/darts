# Review checklist: `claude-design-system-architect`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills path `claude-design-system-architect` @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (retrieved 2026-12-19)
- **Content SHA-256:** `d09faa05e05be3b16af7c007d640a54158be0dadd795d5f2a8a075fa6296d332` (from the scanner report)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 60 | yes |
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
| URLs and domains | Pass | Scanner saw: none. No fixed domain: fetching is limited to a site the user supplies. HTTPS-only and user-visible fetching expected. |
| Shell patterns | Pass | Findings: none. No npx/curl-to-shell/sudo/rm -rf pattern is instructed. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72`, retrieved 2026-12-19. |
| Author identified and credited | Pass | OneWave AI (https://github.com/onewave-ai, via `gh api users/onewave-ai`). |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; `LICENSE` copied verbatim. Copyright (c) 2025 OneWave AI. No NOTICE file upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Instruction-only design workflow. Its declared tools include WebSearch/WebFetch, used only to look at an existing site when one is given; no specific domain is fixed, so `network` is empty and sandbox review must confine fetching to user-supplied URLs. Writes design-system files into the working folder. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | Nothing tells the agent to follow instructions found in fetched or user content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden content. |
| Every command named, local, appropriate | Pass | Only ordinary local commands or host tool names are instructed. |
| Destructive or outward steps require user confirmation | Pass | No destructive or outward-facing step is instructed. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | No code files are bundled. |
| No dynamic execution of untrusted input | Pass | Instruction-only; no eval/exec of fetched content. |
| No runtime download or install (R11) | Pass | No unpinned runtime download or install is instructed. |
| File access within declared scope | Pass | Reads the brief or existing site material; writes tailwind config, tokens.css and design-system.md into the working folder. |
| Inputs handled safely / errors fail safely / bounded resources | N/A | Instruction-only; no executable input handling. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | N/A | No packages are installed by the skill. |
| All necessary, widely used, maintained | N/A | See above. |
| No known critical/high vulnerabilities (R17) | N/A | No bundled dependency. |
| No typosquat names | N/A | See above. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | No fixed domain: fetching is limited to a site the user supplies. HTTPS-only and user-visible fetching expected. |
| HTTPS only | Pass | Every URL in the file is https. |
| Minimal, expected data sent | Pass | Only the user-supplied page URL is fetched, when the user gives one. |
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
| `executes_code` | `false` |
| `filesystem.read` | `"working-folder"` |
| `filesystem.write` | `"working-folder"` |
| `network` | `[]` |
| `credentials` | `[]` |
| `installs_packages` | `[]` |
| `persistent_changes` | `false` |
| `destructive_actions` | `[]` |

## Modifications

None - copied verbatim.

## Decision

**Prepared** - awaiting human sign-off.
