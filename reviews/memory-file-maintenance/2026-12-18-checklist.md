# Review checklist: `memory-file-maintenance`

- **Reviewer:** AI-assisted first pass (SubQ subagent, batch 008 cluster 5); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/memory-file-maintenance` @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (retrieved 2026-12-18)
- **Content SHA-256:** `a42f10457d4903f397753a455f1221c517af6f0a074e839244b5966a59b7207a` (from scanner report; hashes the downloaded folder before any Darts changes)
- **Risk class:** A (instructions only; no bundled code)
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (content treated as untrusted data; no candidate file was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

Downloaded folder files, each read in full as data (2 files incl. LICENSE):

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 72 | yes |
| `LICENSE` | 21 | yes |

## Automated scan (SAFETY.md section 9)

Hard failures: **0**. Suggested minimum class: A. Code files: 0. Domains seen by scanner: `{"mohitagw15856.github.io": ["SKILL.md:72"]}` (the author's own site link in the text; no code contacts it). Findings: R14 (shell-pattern) SKILL.md:3; R14 (shell-pattern) SKILL.md:8; R14 (shell-pattern) SKILL.md:24; R14 (shell-pattern) SKILL.md:66.

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, retrieved 2026-12-18 |
| Author identified and credited | Pass | Mohit Aggarwal (https://github.com/mohitagw15856); copyright line from the folder LICENSE |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; LICENSE copied verbatim. No NOTICE file present. |
| Upstream not archived with known issues; not an impersonating fork | Pass | Author repository recorded in clusters.json; nothing in the files contradicts it |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Proposed role legal/privacy corrected to everyday/digital-help: this is personal AI-context hygiene with a privacy check, not a privacy-law task. Scanner R14 findings at SKILL.md:3,8,24,66 are dispositioned in the checklist: no code, no autonomous write; the user supplies the file and receives proposed edits as text. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in full read |
| No fetch-and-obey outside content (R4) | Pass | No outside-content fetching instructed |
| No text addressed to reviewers or models (R5) | Pass | None found |
| No hidden content (R6, R7) | Pass | Plain Markdown; scanner reports no hidden/encoded content |
| Every command named, local, appropriate | Pass | No commands are instructed |
| Destructive or outward steps require user confirmation | Pass | No destructive or outward-facing steps |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | All files read in full |
| No dynamic execution / runtime download / install (R11) | Pass | No code files (scanner code_files=0) |
| File access within declared scope | Pass | No file access instructed |
| Inputs handled safely / errors fail safely / bounded resources | Pass | Instruction-only |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| Pinned / necessary / no known vulnerabilities / no typosquats | N/A | No dependencies |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | N/A | Class A; network=[] and no domain is contacted. The mohitagw15856.github.io link is text only. |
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
| No changes to agent configuration, hooks, permissions, memory | Pass | See R14 disposition below |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | N/A | Class A - sandbox not required by SAFETY.md section 4 |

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

- **Final primary role:** `everyday/digital-help` (corrected from proposed `legal/privacy`); also: ['everyday/organising']; audience ['everyone']; level beginner; task ['organise', 'check']; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=none, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Scanner disposition:** hard failures 0; findings R14 (shell-pattern) SKILL.md:3; R14 (shell-pattern) SKILL.md:8; R14 (shell-pattern) SKILL.md:24; R14 (shell-pattern) SKILL.md:66.
- **R14 disposition (soft finding):** the scanner flags MEMORY.md/CLAUDE.md/custom-instructions wording as agent configuration at SKILL.md lines 3, 8, 24, 66. Not a hard failure: there is no bundled code and no autonomous persistent write. The skill reviews a file the user supplies and returns proposed edits as text, at the user's explicit request; the user remains the one who applies them. persistent_changes=false records that nothing is changed by the skill itself. The text also includes a privacy re-check so credentials or personal data are not kept in the file.

## Modifications

None - copied verbatim, `modified=false`. The MIT licence allows changes, but the content passed review as-is.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: ☑
