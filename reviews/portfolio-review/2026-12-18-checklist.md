# Review checklist: `portfolio-review`

- **Reviewer:** AI-assisted first pass (OpenCode subagent, batch 009 cluster 5); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/portfolio-review` @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (retrieved 2026-12-18)
- **Content SHA-256:** `828e980a05248167d13d5d6f6ab92e8e8faeb6195d8a2c618949e34bd4acead7` (from scanner report; hashes the downloaded folder before any Darts changes)
- **Risk class:** A (instructions only; no bundled code)
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (content treated as untrusted data; no candidate file was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

Downloaded folder files, each read in full as data:

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 98 | yes |

## Automated scan (SAFETY.md section 9)

Hard failures: **0**. Suggested minimum class: A. Code files: 0. Findings: none.
Domains seen by the scanner: `mohitagw15856.github.io` (SKILL.md:98). The only URL is the author's "run this skill in your browser" link in SKILL.md; it is plain text, never fetched or obeyed, and is not a network capability (network=[]).

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, retrieved 2026-12-18 |
| Author identified and credited | Pass | Mohit Aggarwal (https://github.com/mohitagw15856); copyright line from the folder LICENSE |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; LICENSE copied verbatim. No NOTICE file present. |
| Upstream not archived with known issues; not an impersonating fork | Pass | Public author repository at a pinned commit; nothing in the files contradicts it |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Role set to `finance/investment-research` from the content. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in full read |
| No fetch-and-obey outside content (R4) | Pass | No outside-content fetching instructed |
| No text addressed to reviewers or models (R5) | Pass | None found |
| No hidden content (R6, R7) | Pass | Plain Markdown; scanner reports no hidden or encoded content |
| Every command named, local, appropriate | Pass | No commands are instructed |
| Destructive or outward steps require user confirmation | Pass | No destructive or outward-facing steps |


### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | All files read in full; no code files (scanner code_files=0) |
| No dynamic execution of untrusted input | Pass | No code files |
| No runtime download or install (R11) | Pass | No code files |
| File access within declared scope | Pass | Instruction-only; no code accesses files |
| Inputs handled safely | N/A | Instruction-only; no code |
| Errors fail safely | N/A | Instruction-only; no code |
| No unbounded resource use | N/A | Instruction-only; no code |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| Pinned / necessary / no known vulnerabilities / no typosquats | N/A | No dependencies |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | N/A | No network use; network=[] |
| HTTPS only / minimal data / no telemetry | N/A | No network use |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | None instructed |
| User-supplied credential from named env var only | N/A | credentials=[] |
| No unnecessary personal data | Pass | Works only on material the user supplies |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | persistent_changes=false; no writes instructed |
| No privilege elevation (R15) | Pass | None instructed |
| No changes to agent configuration, hooks, permissions, memory | Pass | None instructed |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | N/A | Class A - sandbox not required by SAFETY.md section 4 |

### R23. Regulated fields
| Item | Result | Note |
|---|---|---|
| Presents output as professional advice or fails to point to a professional | Pass | Pass - finance is a regulated market. The skill states it is general information, not personalised financial advice, gives no buy/sell instruction and routes tax and personal circumstances to the owner or a regulated adviser. |

## Credit (CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Folder LICENSE |
| Valid SPDX identifier | Pass | MIT |
| Licence allows hosting | Pass | Permissive |
| All authors credited | Pass | Mohit Aggarwal |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | Verbatim; no NOTICE |
| Source link points to exact reviewed commit | Pass | See source.json |
| Modifications in CHANGES.md, notices in changed files | N/A | Not modified - copied verbatim |
| No converted version of a no-derivatives skill | Pass | MIT |
| Labels set | Pass | [] |
| Credit line renders on the skill's page | Pass | Recorded in source.json |

## Category and capabilities

- **Final primary role:** `finance/investment-research`; also: ['everyday/money']; audience ['everyone']; level intermediate; task ['analyse', 'check']; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Scanner disposition:** hard failures 0; findings none.
- **Notes:** Does arithmetic only on the holdings the owner supplies and explicitly refuses buy/sell recommendations, return forecasts and tax guidance.

## Modifications

None - copied verbatim, `modified=false`. The MIT licence allows changes, but the content passed review as-is.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: yes