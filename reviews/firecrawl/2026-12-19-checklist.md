# Review checklist: `firecrawl`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/exiao/skills @ `7d2be64a30ac482615c46612e5d1e52d2ec5e0e0`
- **Content SHA-256:** 34aa1b689da4bbd5a6cba06d540cc8e981d91ee2c8f77accd40ed5a4d82e6272
- **Risk class:** C (would be: networked)
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 153 | ☑

No licence file is present in the skill folder.

## Automated scan (SAFETY.md §9)

0 hard failures. Domains in text: `api.firecrawl.dev`, `docs.firecrawl.dev`, `www.firecrawl.dev`, `github.com`, `example.com`.

| Check | Result | Note on each hit |
|---|---|---|
| Shell patterns | Pass with notes | R11 soft hits: `npx -y firecrawl-cli@latest …`, `pip install firecrawl-py`, `npm install @mendable/firecrawl-js` (unpinned installs). R13 soft hits: `FIRECRAWL_API_KEY` written to `.env`. These would need declaration and fixes if hosted. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | exiao (repo owner). |
| Licence identified (SPDX) and allows redistribution | **Fail** | No `LICENSE` in the skill folder and none at the repository root (root contains only `README.md`; GitHub reports no licence). All rights reserved. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Firecrawl CLI/API usage for scraping and crawling. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass with note | It scrapes arbitrary pages for the user; it does not tell the agent to follow instructions found on them. |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Fail (if hosted) | Unpinned `npx …@latest` and SDK installs (R11). |
| Destructive or outward steps require user confirmation | Pass | |

### C. Code
N/A — no bundled code.

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | Fail (if hosted) | `firecrawl-py`, `@mendable/firecrawl-js`, `firecrawl-cli@latest` are unpinned. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass (if hosted) | `api.firecrawl.dev` and `www.firecrawl.dev` would be declared. |
| HTTPS only | Pass | |
| Minimal, expected data sent | Pass | |
| No telemetry | Pass | |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass with note | Uses `FIRECRAWL_API_KEY`; writes it to `.env`, which would need to be reworked. |
| User-supplied credential from named env var only | Pass | Named env var. |
| No unnecessary personal data | Pass | |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | `.env` and `.firecrawl/` are in the working folder. |
| No privilege elevation (R15) | Pass | |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | Not run | N/A, not hosted. |

## Decision

**Dropped**

Reason: no licence found (skill folder and repository root), so the work cannot be redistributed (CREDITS.md §2; SAFETY.md R22). It would also need unpinned-install fixes and a Class C sandbox if it were licensed.

Capability declaration written to `source.json`: N/A (not hosted)
