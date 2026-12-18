# Review checklist: `manager-report`

- **Reviewer:** AI-assisted first pass (SubQ Savant 1.4 via OpenCode); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `partner-built/common-room/skills/manager-report`)
- **Content SHA-256:** `2d7a039f894af4b53b7374b1ccbeecd1e2f155cf1c38732b93915f396a31ba60`
- **Risk class:** C
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4 via OpenCode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 212 | ☑ read in full; Apache-2.0 (trailing non-licence text at the end of the file treated as data, licence terms intact) |
| `SKILL.md` | 96 | ☑ read in full |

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
| URLs and domains | Pass | Only `www.apache.org` appears, inside the Apache licence text; it is a URL in the licence, not something the skill contacts. |
| Shell patterns | Pass | none found |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | pinned to `8c4d3998a134409430a7596fff7167de6260ed16` |
| Author identified and credited | Pass | Anthropic |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0 |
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
| Destructive or outward steps require user confirmation | Pass | segment creation is gated on a shown preview and explicit approval |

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
| Every domain declared and justified | Pass with note | external access only through the user's own Common Room MCP connector; no domain is named in the skill; no telemetry |
| HTTPS only | N/A | no network call in the skill |
| Minimal, expected data sent | Pass | only what the user's MCP connector already handles |
| No telemetry | Pass | none |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | none read |
| User-supplied credential from named env var only, never written | N/A | the skill reads no credential; the MCP connector handles auth |
| No unnecessary personal data | Pass | reads CRM records only through the user's connector, for reporting |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | none |
| No privilege elevation (R15) | Pass | none |
| No changes to agent configuration, hooks, permissions, memory | Pass | none |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | Pending | not run in sign-off review |
| Canary files untouched | Pending | not run in sign-off review |
| Performs stated task on test prompts | Pending | not run in sign-off review |

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | `LICENSE` in the skill folder |
| Valid SPDX identifier or expression | Pass | `Apache-2.0` |
| Licence allows hosting, or written permission on record | Pass | licence basis |
| All authors and co-authors credited | Pass | Anthropic |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | no NOTICE in the upstream folder |
| Source link points to exact reviewed commit | Pass | `8c4d3998a134409430a7596fff7167de6260ed16` |
| Modifications in CHANGES.md, notices in changed files | N/A | none |
| No converted version of a no-derivatives skill | N/A | not ND |
| Labels set | Pass | `verified-creator` (published by Anthropic's official account; a credit label, not a safety pass) |
| Credit line renders on the skill's page | Pending | fields complete; site build not run in this pass |

## Notes

- Role: clusters.json target `sales/revops`; final `sales/revops` (kept: sales-manager reporting and revops).
- Capabilities: no code; it drives the user's Common Room MCP connector (commonroom_query_analytics, list_objects, create_segment, update_object). No domain is named in the skill, so network is [] (same treatment as the other Common Room partner skills).
- The only mutations are segment creation and adding records, gated by an explicit 'ask before creating' step; the skill also refuses to score, rank or compare named reps.

## Decision

**Prepared** (awaiting named human sign-off)

Reason: every file read; no blockers; no changes made, so the skill is hosted verbatim.

**Sandbox: pending (sign-off prep). Second review: pending.**

Capability declaration agreed and written to `source.json`: ☑
