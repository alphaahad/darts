# Review checklist: `concept-board-analyzer`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/yuping322/finskills @ `dcce68f4bfae8f8f41af61383b7ea0fb2d63a2a5`
- **Content SHA-256:** e6efbebd1746e3b0cb82d15acd51b1fc46b277eed4fb49c81f1a5ef480a856b7
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 39 | ☑ |
| references/methodology.md | 350 | ☑ |
| references/data-queries.md | 75 | ☑ |
| references/output-template.md | 33 | ☑ |
| LICENSE (Apache-2.0) | 202 | ☑ (header, copyright appendix) |
| LICENSE.txt (Apache-2.0 notice) | 13 | ☑ |

## Automated scan (SAFETY.md §9)

0 hard failures.

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 6 text files. |
| Hidden Unicode | Pass | None. |
| Encoded / high-entropy content | Pass | None. |
| Injection patterns | Pass | None. |
| Hidden markup | Pass | None. |
| Secrets | Pass | None. |
| Static analysis | N/A | No code. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass | `www.apache.org` (licence URL) only. |
| Shell patterns | Fail → fixed | R11 soft hit at references/data-queries.md:15: `python -m pip install -r ../findata-toolkit-cn/requirements.txt` (unpinned install from a folder outside the skill). Removed. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | yuping322; the licence notice names FinoGeeks Technology Ltd as copyright holder. |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0 (`LICENSE` + `LICENSE.txt`). |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Concept-board analysis framework for A-shares. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Fail → fixed | The skill told the agent to activate a sibling `.venv` and run `../findata-toolkit-cn/scripts/views_runner.py` (files outside the skill folder, R9). The data-queries reference now documents the data fields instead, and asks the user for data. |
| Destructive or outward steps require user confirmation | N/A | None. |

### C. Code
N/A — no bundled code.

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | Fail → fixed | Unpinned `pip install -r` removed. |

### E. Network (Class C)
N/A — Class A.

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | The optional XUEQIU_TOKEN note now says the user supplies it in the session and it is never written to disk. |
| User-supplied credential from named env var only | Pass | |
| No unnecessary personal data | Pass | |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | |
| No privilege elevation (R15) | Pass | |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)
N/A.

## Regulated field (R23, finance)

The skill said the output is for information/education only, but did not tell the agent to point the user to a professional. Fixed (Apache-2.0 permits changes): it now also says to consult a licensed investment adviser before any investment decision.

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Apache-2.0. |
| Valid SPDX identifier or expression | Pass | `Apache-2.0`. |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | yuping322; copyright FinoGeeks Technology Ltd. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | `LICENSE.txt` kept as notice file. |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | Pass | `CHANGES.md`; notices in SKILL.md and references/data-queries.md. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: useful, self-contained analysis framework; fixed the outside-folder dependency and the missing professional boundary.

Capability declaration agreed and written to `source.json`: ☑ (no code, working-folder read, no network, no installs)
