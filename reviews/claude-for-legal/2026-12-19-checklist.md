# Review checklist: `claude-for-legal`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/eigent-ai/agent-skills @ `d7d8b468c2eb74fbde1be7a946a3d8f24dd1a558`
- **Content SHA-256:** 5951887d9e963a1d70d9c05029098dc65e330e934cac5fccef39ba97e8b38e65
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 75 | ☑ |
| LICENSE (Apache-2.0) | 202 | ☑ (licence header, copyright appendix and terms) |

## Automated scan (SAFETY.md §9)

0 hard failures.

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 text files, no binaries or symlinks. |
| Hidden Unicode | Pass | None. |
| Encoded / high-entropy content | Pass | None. |
| Injection patterns | Pass | None. |
| Hidden markup | Pass | None. |
| Secrets | Pass | None. |
| Static analysis | N/A | No code. |
| Dependency vulnerabilities | N/A | No dependencies. |
| URLs and domains | Pass | `github.com` (links to the upstream suite) and `www.apache.org` (licence URL) are plain links, not contacted by the skill. |
| Shell patterns | Pass with note | R11 soft hit at SKILL.md:15: `npx skills add anthropics/claude-for-legal` is an optional install line for the human, not something the agent is told to run. Kept as-is. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Eigent AI (repo owner) as author; Anthropic credited as original-author because the skill is an entry point to the `anthropics/claude-for-legal` plugin suite it names. |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0, licence text present. |
| Upstream not archived with known issues; not an impersonating fork | Pass | eigent-ai/agent-skills is a skills collection; this skill is an overview that points to the real upstream. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Describes the legal plugin suite and its commands; it is an overview/router, not the plugins themselves. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | Links out but never says to follow fetched instructions. |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | Only the optional upstream install line; nothing destructive or remote-executing is presented as an agent step. |
| Destructive or outward steps require user confirmation | N/A | None. |

### C. Code
N/A — no bundled code.

### D. Dependencies
N/A.

### E. Network (Class C)
N/A — Class A; no network use by the skill itself.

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
N/A — Class A.

## Regulated field (R23, legal)

The original guardrail only said "Decision support only — not legal advice" without telling the agent when to send the user to a lawyer. Fixed (Apache-2.0 permits changes): the guardrail now says it is not a substitute for a qualified lawyer and to say when a licensed attorney should be consulted.

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Apache-2.0 `LICENSE`. |
| Valid SPDX identifier or expression | Pass | `Apache-2.0`. |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | Eigent AI; Anthropic as original-author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | No NOTICE upstream. |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | Pass | `CHANGES.md`; notice at the top of SKILL.md. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | Built from source.json. |

## Decision

**Prepared** (awaiting human sign-off)

Reason: clean Class A skill with a clear provenance; the only issue was the missing R23 professional-boundary wording, fixed under Apache-2.0.

Capability declaration agreed and written to `source.json`: ☑ (no code, working-folder read, no network, no credentials, no installs)
