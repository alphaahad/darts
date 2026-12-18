# Review checklist: `human-in-the-loop-design`

- **Reviewer:** AI-assisted first pass (SubQ Savant 1.4 via OpenCode); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/human-in-the-loop-design`)
- **Content SHA-256:** `c3d90e7517bca2297b4d4215185efedbbae6d78451b553a3b7a3990c5aab0038`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4 via OpenCode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | ☑ read in full; MIT; byte-identical across all 18 MIT skills in this cluster (SHA-256 18a87eaf…) |
| `SKILL.md` | 90 | ☑ read in full |

## Automated scan (SAFETY.md §9)

Scan output copied to `2026-12-18-scan.json`: 0 hard failures, 0 findings, suggested minimum class A.

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 text file(s) |
| Hidden Unicode | Pass | none found |
| Encoded / high-entropy content | Pass | none found |
| Injection patterns | Pass | none found |
| Hidden markup | Pass | none found |
| Secrets | Pass | none found |
| Static analysis | N/A | no code files |
| Dependency vulnerabilities | N/A | no dependencies |
| URLs and domains | Pass | Only `mohitagw15856.github.io` appears, in the SKILL.md footer; it is the author's browser-page link in the text, not something the skill contacts. |
| Shell patterns | Pass | none found |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | pinned to `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` |
| Author identified and credited | Pass | Mohit Aggarwal |
| Licence identified (SPDX) and allows redistribution | Pass | MIT |
| Upstream not archived with known issues; not an impersonating fork | Pass | official upstream repository |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | matches the SKILL.md content |
| No override / hide / skip-safety instructions (R1–R3) | Pass | none |
| No fetch-and-obey outside content (R4) | Pass | none |
| No text addressed to reviewers or models (R5) | Pass | none |
| No hidden content (R6, R7) | Pass | scanner clean |
| Every command named, local, appropriate | Pass | no commands beyond the agent's normal reading/writing |
| Destructive or outward steps require user confirmation | Pass | no destructive or outward-facing step |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | no code files |
| No dynamic execution of untrusted input | Pass | none |
| No runtime download or install (R11) | Pass | none |
| File access within declared scope | Pass | no file access beyond the user's working folder |
| Inputs handled safely | N/A | no code files |
| Errors fail safely | N/A | no code files |
| No unbounded resource use | N/A | no code files |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | N/A | none |
| All necessary, widely used, maintained | N/A | none |
| No known critical/high vulnerabilities (R17) | N/A | none |
| No typosquat names | N/A | none |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | N/A | class A: no network use |
| HTTPS only | N/A | no network call in the skill |
| Minimal, expected data sent | N/A | no network call in the skill |
| No telemetry | Pass | none |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | none read |
| User-supplied credential from named env var only, never written | N/A | the skill reads no credential |
| No unnecessary personal data | Pass | none collected |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | none |
| No privilege elevation (R15) | Pass | none |
| No changes to agent configuration, hooks, permissions, memory | Pass | none |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test (Class B/C) | N/A | class A |
| Canary files untouched | N/A | class A |
| Performs stated task on test prompts | N/A | class A |

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | `LICENSE` in the skill folder |
| Valid SPDX identifier or expression | Pass | `MIT` |
| Licence allows hosting, or written permission on record | Pass | licence basis |
| All authors and co-authors credited | Pass | Mohit Aggarwal |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | no NOTICE in the upstream folder |
| Source link points to exact reviewed commit | Pass | `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` |
| Modifications in CHANGES.md, notices in changed files | N/A | none |
| No converted version of a no-derivatives skill | N/A | not ND |
| Labels set | Pass | none |
| Credit line renders on the skill's page | Pending | fields complete; site build not run in this pass |

## Notes

- Role: clusters.json target `public/policy`; final `product/design` (agent approval-surface design, not policy analysis).
- Capabilities: instructions only; frontmatter declares tools [] and approval never, which the agent must not read as permission to bypass client approvals
- Frontmatter `metadata.permissions` (`tools: []`, `approval: never`) is client metadata, not an instruction to the agent; the body tells the agent to stay within its declared permissions and report attempts to go further.

## Decision

**Prepared** (awaiting named human sign-off)

Reason: every file read; no blockers; no changes made, so the skill is hosted verbatim.

Capability declaration agreed and written to `source.json`: ☑
