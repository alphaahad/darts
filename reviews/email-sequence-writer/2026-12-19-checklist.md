# Review checklist: `email-sequence-writer`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ryze-ai-adgent/marketing-engineering-skills @ `07b47516f77d92e174a1069629e15297bdb07b58`
- **Content SHA-256:** 895f787ddf46ae1a914c712f6539e585f561cecb9e291f76afa2664cc944906b
- **Risk class:** A (would be)
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 46 | ☑ |

No licence file is present in the skill folder.

## Automated scan (SAFETY.md §9)

0 hard failures, 0 findings. Domains in text: `connector.get-ryze.ai`, `www.get-ryze.ai` (MCP setup links).

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Ryze AI Adgent (repo owner). |
| Licence identified (SPDX) and allows redistribution | **Fail** | No `LICENSE` in the skill folder and none at the repository root (checked: the repo contains only `README.md` at root, GitHub reports no licence). No licence means all rights reserved. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Lifecycle email-sequence writing with strict anti-fabrication rules. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | Only an optional MCP connect command involving a free third-party connector. |
| Destructive or outward steps require user confirmation | Pass | Drafts only. |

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
| No unnecessary personal data | Pass | |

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

Reason: no licence found (skill folder and repository root), so the work cannot be redistributed (CREDITS.md §2; SAFETY.md R22). The content itself looked clean; it can be linked to, or asked about, but not hosted.

Capability declaration written to `source.json`: N/A (not hosted)
