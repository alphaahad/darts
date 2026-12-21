# Review checklist: `childhood`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/thedotmack/claude-mem @ `485dbf63eb77f73b29a8ba2e43a87ca2f6624bb8`
- **Content SHA-256:** 1a80edc9cde7dab074a99c056f48d0bc220cf449c83e830fc6cb829f527d3dd4
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 52 | ☑ |
| LICENSE (Apache-2.0) | 202 | ☑ (header and terms) |

## Automated scan (SAFETY.md §9)

0 hard failures, 0 findings.

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 text files. |
| Hidden Unicode | Pass | None. |
| Encoded / high-entropy content | Pass | None. |
| Injection patterns | Pass | None. |
| Hidden markup | Pass | None. |
| Secrets | Pass | None. |
| Static analysis | N/A | No code. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass | `www.apache.org` (licence URL) only. |
| Shell patterns | Pass | None. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Alex Newman. |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Post-release verification and repair. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Fail → fixed | Referenced sibling skills (`../version-bump/SKILL.md`, `../babysit/SKILL.md`) that are not part of this skill (R9). Replaced with plain descriptions of the repository's own processes. |
| Destructive or outward steps require user confirmation | Pass | Explicitly carries forward existing authorization and asks before rollback, migration or announcements. |

### C. Code
N/A.

### D. Dependencies
N/A.

### E. Network (Class C)
N/A.

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | It says never to print credentials or private result bodies. |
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

## Other notes

- Product-specific in places ("for a claude-mem search release…"), but the workflow generalizes to release babysitting. The `work_state_write` references are phrased "when available", so they degrade gracefully.

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | `LICENSE` (Apache-2.0). |
| Valid SPDX identifier or expression | Pass | `Apache-2.0`. |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | Alex Newman. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | No NOTICE upstream. |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | Pass | `CHANGES.md`; notice at the top of SKILL.md. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: useful release-verification workflow; fixed the only outside-folder dependencies.

Capability declaration agreed and written to `source.json`: ☑ (no code, working-folder read/write, no network)
