# Review checklist: `skill-vetting`

- **Reviewer:** AI-assisted first pass (Muse subagent, batch 007 cluster 4); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/skill-vetting` @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (retrieved 2026-12-18)
- **Content SHA-256:** `2469b5aa98128a500bffd76e4151ddc8fa234f2189c216715e5e7e26d0a05ee0` (from scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 74 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"mohitagw15856.github.io": ["SKILL.md:74"]}. Findings: R3/injection-phrase SKILL.md:26 (hard=False) - 1. **The red-flag sweep — patterns that demand explanation:** credential/secret access (`~/.ssh`, `~/.aws`, `.env`, keychain, tokens) · network exfiltration sha; R14/shell-pattern SKILL.md:26 (hard=False) - persistence location: 1. **The red-flag sweep — patterns that demand explanation:** credential/secret access (`~/.ssh`, `~/.aws`, `.env`, keychain, tokens) · ne; R13/credential-path SKILL.md:26 (hard=False) - browser or OS credential store: 1. **The red-flag sweep — patterns that demand explanation:** credential/secret access (`~/.ssh`, `~/.aws`, `.env`, keychain, to; R13/credential-path SKILL.md:26 (hard=False) - .env file: 1. **The red-flag sweep — patterns that demand explanation:** credential/secret access (`~/.ssh`, `~/.aws`, `.env`, keychain, tokens) · network exfil. Disposition: every hit is in the skill's descriptive red-flag catalogue naming patterns to flag in other skills; reviewed in full, it instructs no credential access, exfiltration or persistence. |
| Injection / shell patterns | Pass | See findings disposition above. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878`, retrieved 2026-12-18 |
| Author identified and credited | Pass | Mohit Aggarwal (https://github.com/mohitagw15856, via `gh api users/mohitagw15856`) |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; LICENSE copied verbatim into `skills/skill-vetting/`. Copyright (c) 2026 Mohit Aggarwal. No NOTICE file was present in the downloaded folder. |
| Upstream not archived with known issues; not an impersonating fork | Pass | Official/author repository as recorded in clusters.json; no contrary evidence found in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Proposed role finance/audit corrected to engineering/security. Scanner hits are the skill's descriptive red-flag catalogue (credential paths, exfiltration shapes, persistence locations named as patterns to flag), not instructions to perform them. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in full read. |
| No fetch-and-obey outside content (R4) | Pass | No instruction to fetch and obey outside content; user-supplied material is treated as the subject of the task. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; scanner reported no findings of this type. |
| Every command named, local, appropriate | Pass | No bundled code; no shell commands are instructed.  |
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
| Every domain declared and justified | N/A | Class A: no network use instructed. |
| HTTPS only / minimal data / no telemetry | N/A | No telemetry or analytics instruction was found in the text read. |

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
| Sandbox test passed, no undeclared behaviour (R18) | N/A | Class A: no sandbox required. |
| Canary files untouched | N/A | N/A |
| Performs stated task on test prompts | Pass (by full read) | Instructions are complete and coherent for the stated task on a full read. |

## Credit (CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Folder LICENSE (repo-root licence as downloaded into the folder). |
| Valid SPDX identifier | Pass | MIT |
| Licence allows hosting | Pass | Permissive licence; redistribution allowed with notice kept. |
| All authors credited | Pass | Mohit Aggarwal as author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | LICENSE copied verbatim; no NOTICE file present. |
| Source link points to exact reviewed commit | Pass | See source above and in source.json. |
| Modifications in CHANGES.md, notices in changed files | Pass | Not modified - copied verbatim. |
| No converted version of a no-derivatives skill | Pass | Licence is not no-derivatives. |
| Labels set | Pass | [] |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `engineering/security` (proposed: `finance/audit`); also: ['engineering/code-review']; audience ['specialist', 'professional']; level advanced; task ['check']; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=working-folder; network=[] (see note); credentials=[] (no env-var credential is named; any service is reached through the user's own authorised connector, if used); installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Scanner disposition:** Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"mohitagw15856.github.io": ["SKILL.md:74"]}. Findings: R3/injection-phrase SKILL.md:26 (hard=False) - 1. **The red-flag sweep — patterns that demand explanation:** credential/secret access (`~/.ssh`, `~/.aws`, `.env`, keychain, tokens) · network exfiltration sha; R14/shell-pattern SKILL.md:26 (hard=False) - persistence location: 1. **The red-flag sweep — patterns that demand explanation:** credential/secret access (`~/.ssh`, `~/.aws`, `.env`, keychain, tokens) · ne; R13/credential-path SKILL.md:26 (hard=False) - browser or OS credential store: 1. **The red-flag sweep — patterns that demand explanation:** credential/secret access (`~/.ssh`, `~/.aws`, `.env`, keychain, to; R13/credential-path SKILL.md:26 (hard=False) - .env file: 1. **The red-flag sweep — patterns that demand explanation:** credential/secret access (`~/.ssh`, `~/.aws`, `.env`, keychain, tokens) · network exfil. Disposition: every hit is in the skill's descriptive red-flag catalogue naming patterns to flag in other skills; reviewed in full, it instructs no credential access, exfiltration or persistence.
- **Issue note:** Proposed role finance/audit corrected to engineering/security. Scanner hits are the skill's descriptive red-flag catalogue (credential paths, exfiltration shapes, persistence locations named as patterns to flag), not instructions to perform them.

## Modifications

None.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: ☑
