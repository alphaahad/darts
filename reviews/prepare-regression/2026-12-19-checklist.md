# Review checklist: `prepare-regression`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/trailofbits/skills @ `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5`
- **Content SHA-256:** 72f15b2a1092c93c8800c73f6b329f35bd5e361f5f080eec99e6ec4495a53f42
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 47 | ☑ |
| LICENSE (CC-BY-SA-4.0) | 428 | ☑ (header and terms) |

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
| URLs and domains | Pass | None. |
| Shell patterns | Pass | None. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Trail of Bits. |
| Licence identified (SPDX) and allows redistribution | Pass | CC-BY-SA-4.0, labelled copyleft. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Pinning S0/S1 and freezing PR context for a regression investigation. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Fail → fixed | Pointed at `../../references/evidence.md`, `../../docs/regression-definition.md` and `../../scripts/snapshot.py`, none of which are part of this skill (R9). Rewritten to describe the project's own standard/evidence contract and equivalent local Git snapshot commands. |
| Destructive or outward steps require user confirmation | Pass | Read-only git operations; exports are kept pristine. |

### C. Code
N/A — no bundled code.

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

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | CC-BY-SA-4.0. |
| Valid SPDX identifier or expression | Pass | `CC-BY-SA-4.0`. |
| Licence allows hosting, or written permission on record | Pass | Strong copyleft; labelled. |
| All authors and co-authors credited | Pass | Trail of Bits. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | Pass | `CHANGES.md`; notice at the top of SKILL.md. Changes stay CC-BY-SA-4.0. |
| No converted version of a no-derivatives skill | Pass | Modifiable licence. |
| Labels set | Pass | `copyleft`. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: sound regression-preparation workflow; fixed the outside-folder file dependencies so the skill stands alone.

Capability declaration agreed and written to `source.json`: ☑ (no code, working-folder read/write, no network)
