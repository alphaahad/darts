# Review checklist: `github-actions-gen`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/laolaoshiren/claude-code-skills-zh @ `2ba4f7b43451ce50b59a49b588b7a3f3fa665868`
- **Content SHA-256:** 52afec240896b7f5129b46ab9f6959ec8b3b3cb0214a3802fd380217f03d2b5d
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 143 | ☑ |
| LICENSE (MIT) | 21 | ☑ |

## Automated scan (SAFETY.md §9)

0 hard failures.

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 text files. |
| Hidden Unicode | Pass | None. |
| Encoded / high-entropy content | Pass | None. |
| Injection patterns | Pass | None. |
| Hidden markup | Pass | None. |
| Secrets | Pass | None. |
| Static analysis | N/A | YAML example only. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass | None. |
| Shell patterns | Pass with note | R13 soft hit at SKILL.md:119: `.env` appears in "confirm the diff contains no tokens, accounts, real webhooks, `.env` or unrelated config" — a check that secrets are NOT written. Not a credential read. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | 老实人 (laolaoshiren). |
| Licence identified (SPDX) and allows redistribution | Pass | MIT. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Generates hardened GitHub Actions workflows from real project evidence. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | The opposite: least privilege, pinned SHAs, no secrets in logs. |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | `actionlint`, YAML checks and the project's own lint/test/build. |
| Destructive or outward steps require user confirmation | Pass | Release/deploy workflows only on explicit request and behind Environments. |

### C. Code
N/A.

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | Pass | It tells the agent to pin Actions to full commit SHAs. |

### E. Network (Class C)
N/A.

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | |
| User-supplied credential from named env var only | Pass | Prefers OIDC and GitHub Secrets; never writes them. |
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
| Valid SPDX identifier or expression | Pass | `MIT`. |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | 老实人. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | N/A | Unmodified. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: high-quality, security-conscious CI guidance; no code, no outside files.

Capability declaration agreed and written to `source.json`: ☑ (no code, working-folder read/write, no network)
