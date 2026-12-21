# Review checklist: `icp-research-assistant`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ryze-ai-adgent/marketing-engineering-skills @ `07b47516f77d92e174a1069629e15297bdb07b58`
- **Content SHA-256:** 737fa43da782411d3a7149eb000ea2f4240b4c2d67829655fadde7421b78764d
- **Risk class:** A (would be)
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 44 | ☑

No licence file is present in the skill folder.

## Automated scan (SAFETY.md §9)

0 hard failures, 0 findings. Domains in text: `connector.get-ryze.ai`, `www.get-ryze.ai` (MCP setup links).

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Ryze AI Adgent (repo owner). |
| Licence identified (SPDX) and allows redistribution | **Fail** | No `LICENSE` in the skill folder and none at the repository root (the repo root contains only `README.md`; GitHub reports no licence). All rights reserved. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Builds an ICP and personas from the user's own customer data, with anti-invention rules. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | Only an optional MCP connect command. |
| Destructive or outward steps require user confirmation | Pass | Analysis only. |

### C. Code
N/A.

### D. Dependencies
N/A.

### E. Network (Class C)
N/A.

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | |
| User-supplied credential from named env var only | N/A | |
| No unnecessary personal data | Pass | It handles customer lists the user supplies, and tells the agent not to estimate missing data. |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | |
| No privilege elevation (R15) | Pass | |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)
N/A.

## Decision

**Dropped**

Reason: no licence found (skill folder and repository root), so the work cannot be redistributed (CREDITS.md §2; SAFETY.md R22). Content itself was clean; link-only unless the author adds a licence.

Capability declaration written to `source.json`: N/A (not hosted)
