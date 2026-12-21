# Review checklist: `privacy-policy`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/phuryn/pm-skills @ `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`
- **Content SHA-256:** bf126d607ecabb0c5ef16e5e51e6d3bc2171a434c97dd63fb9fea429b130c3ac
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 238 | ☑ |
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
| Static analysis | N/A | No code. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass | None. |
| Shell patterns | Pass | None. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Pawel Huryn. |
| Licence identified (SPDX) and allows redistribution | Pass | MIT. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Drafts a privacy policy with legal-review markers. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | Step 1 may visit the user's product URL for facts only. |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | N/A | No commands. |
| Destructive or outward steps require user confirmation | N/A | None. |

### C. Code
N/A.

### D. Dependencies
N/A.

### E. Network (Class C)
N/A — Class A.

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

## Regulated field (R23, legal)

Pass. The skill opens with a strong disclaimer ("does not constitute legal advice", "always have a qualified attorney … review") and marks clauses needing legal review, so it does not present itself as a substitute for a professional.

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | `LICENSE` (MIT). |
| Valid SPDX identifier or expression | Pass | `MIT`. |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | Pawel Huryn. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | N/A | Unmodified. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: clean Class A drafting skill with an explicit professional boundary.

Capability declaration agreed and written to `source.json`: ☑ (no code, no file access, no network)
