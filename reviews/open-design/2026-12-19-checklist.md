# Review checklist: `open-design`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/eigent-ai/agent-skills path `skills/web-and-frontend-development/open-design` @ `d7d8b468c2eb74fbde1be7a946a3d8f24dd1a558` (retrieved 2026-12-19)
- **Content SHA-256:** `5931e84776251214b0fb0d4086094b2ad71b7dee645a6309b91e46a13c546ecd` (hash of the hosted folder after the documented modification; the scan report is the original scan)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 65 | yes |
| `LICENSE` | 201 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 files, all plain text; no binaries, archives, symlinks or oversized files. |
| Hidden Unicode / encoded content / hidden markup | Pass | No findings. |
| Injection patterns | Pass | No findings. |
| Secrets | Pass | No committed keys or tokens. |
| Static analysis | N/A | No code files (scanner code_files=0). |
| Dependency vulnerabilities | N/A | No bundled dependencies. |
| URLs and domains | Pass | Scanner saw: github.com, www.apache.org. Links are documentation or further reading only; nothing is contacted. |
| Shell patterns | Pass | Findings: R11 shell-pattern at SKILL.md:15 (non-hard) - explained below. The scanner hit on line 15 was `npx skills add nexu-io/open-design`, an unpinned runtime install (SAFETY.md R11). It was removed in this copy; no install command remains. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/eigent-ai/agent-skills @ `d7d8b468c2eb74fbde1be7a946a3d8f24dd1a558`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Eigent AI (https://github.com/eigent-ai, via `gh api users/eigent-ai`). |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0; `LICENSE` copied verbatim. Copyright 2026 @ Eigent.AI. No NOTICE file upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Instruction-only prototyping workflow. One unpinned upstream install line was removed (see Modifications); the remaining workflow generates sandboxed HTML prototypes and export files in the working folder. No network, credentials or code execution remain. |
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
| No runtime download or install (R11) | Pass | The scanner hit on line 15 was `npx skills add nexu-io/open-design`, an unpinned runtime install (SAFETY.md R11). It was removed in this copy; no install command remains. |
| File access within declared scope | Pass | Writes prototype and export files into the working folder; no file outside it is touched. |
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
| Every domain declared and justified | N/A | Risk class A: no network use. |
| HTTPS only | N/A | No network use. |
| Minimal, expected data sent | N/A | No network use. |
| No telemetry | N/A | No network use. |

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
| Sandbox test passed, no undeclared behaviour (R18) | N/A | Class A. |
| Canary files untouched | N/A | Class A. |
| Performs stated task on test prompts | N/A | Class A. |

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

Modified (Apache-2.0 allows it):

- `SKILL.md`: removed the unpinned upstream install line `npx skills add nexu-io/open-design` (SAFETY.md R11). The repository link two lines above is kept. A modification notice was added after the frontmatter.
- `CHANGES.md` added.

Our changes are offered under the same Apache-2.0 licence. The original author has not reviewed or approved them.

## Decision

**Prepared** - awaiting human sign-off.
