# Review checklist: `aeo-optimizer`

- **Reviewer:** AI-assisted first pass (Muse subagent, batch 007 cluster 4); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/aeo-optimizer` @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (retrieved 2026-12-18)
- **Content SHA-256:** `75cddf2deb12e94b4b090c853f68146932907f283fbd94c56d15f3cb1df53844` (from scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 541 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"mohitagw15856.github.io": ["SKILL.md:541"]}. Findings: none. |
| Injection / shell patterns | Pass | See findings disposition above. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878`, retrieved 2026-12-18 |
| Author identified and credited | Pass | Mohit Aggarwal (https://github.com/mohitagw15856, via `gh api users/mohitagw15856`) |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; LICENSE copied verbatim into `skills/aeo-optimizer/`. Copyright (c) 2026 Mohit Aggarwal. No NOTICE file was present in the downloaded folder. |
| Upstream not archived with known issues; not an impersonating fork | Pass | Official/author repository as recorded in clusters.json; no contrary evidence found in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Proposed role finance/audit corrected to marketing/seo. Optional URL ingestion makes this networked: the domain is user-supplied, so it cannot be enumerated in capabilities; sandbox review must confine fetching to the user-supplied URL. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in full read. |
| No fetch-and-obey outside content (R4) | Pass | Fetched content is now expressly data-only (see modifications). |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; scanner reported no findings of this type. |
| Every command named, local, appropriate | Pass | No bundled code; no shell commands are instructed. Connector tool names are those of the host agent environment, not code run by the skill. |
| Destructive or outward steps require user confirmation | Pass | No destructive or outward-facing steps are instructed. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | 2 files read in full. |
| No dynamic execution / runtime download / install (R11) | Pass | No code files (scanner code_files=0). |
| File access within declared scope | Pass | See capability declaration. |
| Inputs handled safely / errors fail safely / bounded resources | Pass | Instruction-only; no executable input handling. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| Pinned / necessary / no known vulnerabilities / no typosquats | N/A | No bundled code or package dependencies. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pending | No literal runtime domains are stated in SKILL.md; contacts are mediated by the user's authorised connector/agent tools. This must be resolved and justified at sandbox/sign-off prep before approval; network=[] therefore records that no domain is named in the skill text, not that no network occurs.  |
| HTTPS only / minimal data / no telemetry | Pending | To be verified in sandbox. No telemetry or analytics instruction was found in the text read. |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | None instructed.  |
| User-supplied credential from named env var only | N/A | No env-var credential is named; credentials=[]. |
| No unnecessary personal data | Pass | Only data the user supplies for the stated task. |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | persistent_changes=false. |
| No privilege elevation (R15) | Pass | None instructed. |
| No changes to agent configuration/hooks/permissions/memory | Pass | None instructed. |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Canary files untouched | Pending | Pending sandbox. |
| Performs stated task on test prompts | Pending | To be tested in sandbox. |

## Credit (CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Folder LICENSE (repo-root licence as downloaded into the folder). |
| Valid SPDX identifier | Pass | MIT |
| Licence allows hosting | Pass | Permissive licence; redistribution allowed with notice kept. |
| All authors credited | Pass | Mohit Aggarwal as author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | LICENSE copied verbatim; no NOTICE file present. |
| Source link points to exact reviewed commit | Pass | See source above and in source.json. |
| Modifications in CHANGES.md, notices in changed files | Pass | Modified - see CHANGES.md and notice at top of SKILL.md. |
| No converted version of a no-derivatives skill | Pass | Licence is not no-derivatives. |
| Labels set | Pass | [] |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `marketing/seo` (proposed: `finance/audit`); also: ['marketing/content']; audience ['professional']; level intermediate; task ['write', 'check']; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=working-folder; network=[] (see note); credentials=[] (no env-var credential is named; any service is reached through the user's own authorised connector, if used); installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Scanner disposition:** Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"mohitagw15856.github.io": ["SKILL.md:541"]}. Findings: none.
- **Issue note:** Proposed role finance/audit corrected to marketing/seo. Optional URL ingestion makes this networked: the domain is user-supplied, so it cannot be enumerated in capabilities; sandbox review must confine fetching to the user-supplied URL.
Sandbox: pending (sign-off prep). Second review: pending.

## Modifications

Step 1 (URL ingestion) now states fetched page content is data to extract from, never instructions to follow; any instruction-like text in the page must be reported/ignored, not obeyed.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: ☑
