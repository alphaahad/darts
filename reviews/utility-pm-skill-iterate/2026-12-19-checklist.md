# Review checklist: `utility-pm-skill-iterate`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 7); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/product-on-purpose/pm-skills path `skills/utility-pm-skill-iterate` @ `3c3f17a1ca290f05b6aca5c7be0012711756be14` (retrieved 2026-12-19)
- **Content SHA-256:** `acf520d624478de4464ca18f61328c4e6dde2c9887c852b819a2f9d749cb8fb2` (from the scanner report)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `evals/trigger-fixtures.json` | 130 | yes |
| `HISTORY.md` | 29 | yes |
| `LICENSE` | 189 | yes |
| `references/EXAMPLE.md` | 186 | yes |
| `references/TEMPLATE.md` | 41 | yes |
| `SKILL.md` | 312 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 6 files, all plain text; no binaries, archives, symlinks or oversized files. |
| Hidden Unicode / encoded content / hidden markup | Pass | No findings. |
| Injection patterns | Pass | No findings. |
| Secrets | Pass | No committed keys or tokens. |
| Static analysis | N/A | No code files (scanner code_files=0). |
| Dependency vulnerabilities | N/A | No packages: the JSON eval fixtures are data, not code. |
| URLs and domains | Pass | Scanner saw: www.apache.org. www.apache.org appears only inside the licence text; nothing is contacted. |
| Shell patterns | Pass | Findings: none. No npx/curl-to-shell/sudo/rm -rf pattern is instructed. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/product-on-purpose/pm-skills @ `3c3f17a1ca290f05b6aca5c7be0012711756be14`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Product on Purpose (https://github.com/product-on-purpose, via the GitHub API). |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0; `LICENSE` copied verbatim. Copyright 2026 Jonathan Prisant. Apache-2.0; the licence text is copied verbatim and no NOTICE file was shipped upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Instruction-only workflow for editing an existing PM skill: it reads the target skill's files, normalises the requested changes, previews them, writes only on confirmation and suggests a version bump. It edits files in the user's working folder only. No network, credentials or destructive actions. |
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
| No dynamic execution of untrusted input | Pass | No eval/exec of fetched content; see above. |
| No runtime download or install (R11) | Pass | No unpinned runtime download or install is instructed. |
| File access within declared scope | Pass | Reads and writes the target skill's files in the working folder, after a preview and explicit confirmation. |
| Inputs handled safely / errors fail safely / bounded resources | N/A | Instruction-only; no executable input handling. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | N/A | No packages: the JSON eval fixtures are data, not code. |
| All necessary, widely used, maintained | N/A | See above. |
| No known critical/high vulnerabilities (R17) | N/A | No bundled dependency. |
| No typosquat names | N/A | See above. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | N/A | Risk class A/B: no network use. |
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

None - copied verbatim.

## Decision

**Prepared** - awaiting human sign-off.
