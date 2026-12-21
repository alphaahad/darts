# Review checklist: `reading-receipt`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 7); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/kazukinagata/shinkoku path `skills/reading-receipt` @ `607574d5e5ce63898b2560e083a555d074ef258d` (retrieved 2026-12-19)
- **Content SHA-256:** `9b4f73e7e63ac933b844bd15efc2e7e072183195a26a299c4a457a55061f34d7` (from the scanner report) - pins the reviewed upstream content; the hosted copy has the documented modifications
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `README.md` | 27 | yes |
| `SKILL.md` | 127 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 3 files, all plain text; no binaries, archives, symlinks or oversized files. |
| Hidden Unicode / encoded content / hidden markup | Pass | No findings. |
| Injection patterns | Pass | No findings. |
| Secrets | Pass | No committed keys or tokens. |
| Static analysis | N/A | No code files (scanner code_files=0). |
| Dependency vulnerabilities | N/A | No bundled dependencies. |
| URLs and domains | Pass | Scanner saw: none. Links are documentation or further reading only; nothing is contacted. |
| Shell patterns | Pass | Findings: none. No npx/curl-to-shell/sudo/rm -rf pattern is instructed. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/kazukinagata/shinkoku @ `607574d5e5ce63898b2560e083a555d074ef258d`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Kazu (https://github.com/kazukinagata, via the GitHub API). |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; `LICENSE` copied verbatim. Copyright (c) 2025 Kazuki Nagata. No NOTICE file upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Instruction-only document reader: the agent reads receipt/certificate images or PDFs with its own Read tool and returns structured data. It may call the local `shinkoku` CLI for PDF text extraction or conversion when available. No network, credentials or destructive actions. An accounting/tax-professional boundary section was added during review (R23). |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | Nothing tells the agent to follow instructions found in fetched or user content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden content. |
| Every command named, local, appropriate | Pass | Read tool on user-provided images; `shinkoku pdf extract-text`/`to-image` is a local CLI from the same upstream project, used only if installed. |
| Destructive or outward steps require user confirmation | Pass | No destructive or outward-facing step is instructed. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | No code files are bundled. |
| No dynamic execution of untrusted input | Pass | No eval/exec of fetched content; see above. |
| No runtime download or install (R11) | Pass | No unpinned runtime download or install is instructed. |
| File access within declared scope | Pass | Reads the user's document images/PDFs in the working folder; writes nothing. |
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
| `filesystem.write` | `"none"` |
| `network` | `[]` |
| `credentials` | `[]` |
| `installs_packages` | `[]` |
| `persistent_changes` | `false` |
| `destructive_actions` | `[]` |

## Modifications

- `SKILL.md`: added an accounting/tax-professional boundary section (R23). See `CHANGES.md`.

## Decision

**Prepared** - awaiting human sign-off.
