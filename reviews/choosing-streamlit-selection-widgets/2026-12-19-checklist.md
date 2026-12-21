# Review checklist: `choosing-streamlit-selection-widgets`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/iusztinpaul/designing-real-world-ai-agents-workshop @ `ea4f6e949f66a3535e54ed02f345e2ec64b2176e`
- **Content SHA-256:** 640ba562f6973f4ea648f3d7779bfaf63964057cb5732f7883ff3d16b81dbbd6
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 139 | ☑ |
| LICENSE (MIT) | 21 | ☑ |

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
| Static analysis | N/A | Code snippets are illustrative examples inside markdown, not bundled scripts. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass | `docs.streamlit.io` links only. |
| Shell patterns | Pass | None. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Paul Iusztin. |
| Licence identified (SPDX) and allows redistribution | Pass with note | The folder `LICENSE` is MIT (repo root, "Copyright (c) 2026 Paul Iusztin, Towards AI Inc"). The SKILL.md frontmatter says `license: Apache-2.0`. Both are permissive and allow hosting; recorded MIT because that is the licence text actually supplied with the skill's files. Flagged for the human in case upstream should clarify. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Widget-selection guidance with examples. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | Only local `streamlit` API examples. |
| Destructive or outward steps require user confirmation | N/A | None. |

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
| Licence found for the skill's own files | Pass | `LICENSE` (MIT). |
| Valid SPDX identifier or expression | Pass | `MIT` (frontmatter says Apache-2.0 — see note above). |
| Licence allows hosting, or written permission on record | Pass | Both candidate licences allow it. |
| All authors and co-authors credited | Pass | Paul Iusztin. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | N/A | Unmodified. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: clean Class A developer-education skill; only open point is the MIT vs Apache-2.0 frontmatter mismatch, which does not block hosting.

Capability declaration agreed and written to `source.json`: ☑ (no code, no file access, no network)
