# Review checklist: `nse-options`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/taracodlabs/aiden @ `bfb5c6a205acfb84180975d89e9cb4405e39046e`
- **Content SHA-256:** de224e745fb28578222e5058d65a0726689b3f28a3be5db63699f37d468bcaca
- **Risk class:** C
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 105 | ☑ |
| skill.json | 26 | ☑ |
| LICENSE (AGPL-3.0) | 661 | ☑ (header and full terms) |

## Automated scan (SAFETY.md §9)

0 hard failures, 0 findings.

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 3 text files. |
| Hidden Unicode | Pass | None. |
| Encoded / high-entropy content | Pass | None. |
| Injection patterns | Pass | None. |
| Hidden markup | Pass | None. |
| Secrets | Pass | None. |
| Static analysis | N/A | No bundled code; inline PowerShell snippets only. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass | `www.nseindia.com` is the declared data source; `fsf.org`/`gnu.org` are licence URLs. |
| Shell patterns | Pass | No `curl \| sh`, no privilege escalation. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | taracodlabs. |
| Licence identified (SPDX) and allows redistribution | Pass with note | Conflicting declarations upstream: `LICENSE` is AGPL-3.0, SKILL.md frontmatter says Apache-2.0, `skill.json` says MIT. Recorded the most restrictive, AGPL-3.0, labelled copyleft, and left the files otherwise verbatim. Upstream should be asked to clarify. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Fetches the NSE options chain and computes OI/PCR/max-pain/IV. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | The PowerShell snippets call only the public NSE site with a browser user-agent; no credentials are read. |
| Destructive or outward steps require user confirmation | Pass | Read-only GET requests; added a caution against placing orders for the user without explicit per-order confirmation. |

### C. Code
N/A — no bundled code. Inline snippets were read line by line: session-cookie setup, REST GET, local aggregation.

### D. Dependencies
N/A.

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | `nseindia.com` only — needed for the options-chain JSON API. |
| HTTPS only | Pass | |
| Minimal, expected data sent | Pass | Only public GET requests; no personal data. |
| No telemetry | Pass | |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | Session cookie is set by the site itself in memory. |
| User-supplied credential from named env var only | N/A | |
| No unnecessary personal data | Pass | |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | |
| No privilege elevation (R15) | Pass | |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | Not run yet | Sandbox: pending (sign-off prep). Second review: pending. |
| Canary files untouched | Not run yet | Sandbox: pending (sign-off prep). Second review: pending. |
| Performs stated task on test prompts | Not run yet | Sandbox: pending (sign-off prep). Second review: pending. |

## Regulated field (R23, finance)

The cautions called PCR/max pain "sentiment indicators, not trading signals" but did not point to a professional. Fixed (AGPL-3.0 permits changes, share-alike kept): added a caution to present the analysis as decision support, point the user to a SEBI-registered investment adviser and never place orders without explicit confirmation.

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | AGPL-3.0 recorded (see conflict note). |
| Valid SPDX identifier or expression | Pass | `AGPL-3.0`. |
| Licence allows hosting, or written permission on record | Pass | Strong copyleft, labelled. |
| All authors and co-authors credited | Pass | taracodlabs. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | Pass | `CHANGES.md`; notice at the top of SKILL.md. The change stays under AGPL-3.0. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | `copyleft`. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: read-only market-data analysis against one named public service; capabilities declared. Sandbox and second review still pending, as required for Class C.

Capability declaration agreed and written to `source.json`: ☑ (inline PowerShell, no file access, network `nseindia.com`, no credentials, no installs)

Sandbox: pending (sign-off prep). Second review: pending.
