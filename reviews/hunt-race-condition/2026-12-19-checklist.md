# Review checklist: `hunt-race-condition`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/elementalsouls/claude-bughunter @ `54a615a88344aca269882156db9fc83ad829f056`
- **Content SHA-256:** 2a56622eedffb84f4d7d3863905569055347e5ce908dc1fb913720b733b6e42d
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 485 | ☑ |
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
| Static analysis | N/A | Code blocks are illustrative payload templates, not bundled scripts. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass | Citations to NVD, HackerOne, PortSwigger, Flatt, Medium; `target.com` is a placeholder. |
| Shell patterns | Pass with note | R15 soft hit at SKILL.md:371: `sudo tcpdump` for the optional Wireshark validation of the reviewer's own attack traffic. This is a local diagnostic run by the tester, not a privilege escalation performed by the skill; noted for sign-off. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Sachin Sharma. |
| Licence identified (SPDX) and allows redistribution | Pass | MIT. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Race-condition hunting methodology for authorized bug-bounty testing. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | No stealth or evasion instructions. |
| No fetch-and-obey outside content (R4) | Pass | Citations are references, not instructions to fetch and obey. |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | curl/Python/Turbo Intruder examples against the tester's own target; no credential theft or persistence. |
| Destructive or outward steps require user confirmation | Pass | Sends test requests to a target the user chooses; framed as authorized testing. |

### C. Code
N/A — no bundled code. Snippets were read and understood: parallel request senders, grep patterns, a Wireshark check.

### D. Dependencies
N/A.

### E. Network (Class C)
N/A — Class A. The agent may send requests with its normal tools to a target the user names, but the skill contacts no fixed service.

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | It uses a session cookie the user supplies in the request template. |
| User-supplied credential from named env var only | Pass with note | The cookie is pasted into a request header by the user; nothing is written to disk. |
| No unnecessary personal data | Pass | |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | |
| No privilege elevation (R15) | Pass | The `sudo tcpdump` line is the user's own diagnostic; noted above. |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)
N/A.

## Other notes

- Dual-use security content: it is a bug-bounty methodology with no malware, evasion or persistence. It stresses verification and reporting, not exploitation for harm.

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | `LICENSE` (MIT). |
| Valid SPDX identifier or expression | Pass | `MIT`. |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | Sachin Sharma. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | N/A | Unmodified. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: instructions-only security methodology, no code, no outside files, no credentials; the optional `sudo tcpdump` diagnostic is the only point worth a human's eye.

Capability declaration agreed and written to `source.json`: ☑ (no code, no file access, no network, no credentials)
