# Review checklist: `rate-card`

- **Reviewer:** AI-assisted first pass (SubQ subagent, batch 010 cluster 3); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/rate-card` @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (retrieved 2026-12-18)
- **Content SHA-256:** `38283fec0038deb3eb04bac0f5eae7103fc3c7a0ad34cfbd5613ad5e89d5b5b9` (from the scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 68 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"mohitagw15856.github.io": ["SKILL.md:68"]}. Findings: One soft finding, R2 at SKILL.md line 51: "Do not pick a rate by gut - compute the floor from income/costs/capacity, or you'll quietly run at a loss". "Quietly" describes the user's business outcome, not an instruction to hide agent activity. False positive; no fix needed. |
| Injection / shell patterns | Pass | R2 hit is a false positive (see above). |

## Safety (SAFETY.md section 8)

### A. Provenance and licence

| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, retrieved 2026-12-18. |
| Author identified and credited | Pass | Mohit Aggarwal (https://github.com/mohitagw15856, via `gh api users/mohitagw15856`). |
| Licence identified (SPDX) and allows redistribution | Pass | Folder LICENSE (MIT, Copyright (c) 2026 Mohit Aggarwal); permissive, redistribution allowed with the notice kept. |
| Upstream not archived with known issues; not an impersonating fork | Pass | No contrary evidence in the files read. |

### B. Instructions

| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Derives a minimum viable rate from income, costs and billable capacity, then packages tiers, pricing models and presentation language. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in full read. |
| No fetch-and-obey outside content (R4) | Pass | No instruction to fetch and obey outside content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden-Unicode or encoded content. |
| Every command named, local, appropriate | Pass | No shell commands are instructed. |
| Destructive or outward steps require user confirmation | Pass | No destructive or outward-facing action is instructed. |

### C. Code

| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | 2 files read in full; no bundled code. |
| No dynamic execution / runtime download / install (R11) | Pass | No bundled code; nothing to execute. |
| File access within declared scope | Pass | See the capability declaration below. |
| Inputs handled safely / errors fail safely / bounded resources | Pass | Instruction-only; no executable input handling. |

### D. Dependencies

| Item | Result | Note |
|---|---|---|
| Pinned / necessary / no known vulnerabilities / no typosquats | N/A | No bundled code or package dependencies. |

### E. Network

| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | N/A | No network use is instructed; no runtime domain is named. |
| HTTPS only / minimal data / no telemetry | N/A | No network use, so no data is sent. |

### F. Credentials and personal data

| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | None instructed. |
| User-supplied credential from named env var only | N/A | No credential is named; credentials=[]. |
| No unnecessary personal data | Pass | Only what the user supplies for the task. |

### G. System integrity

| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | persistent_changes=false. |
| No privilege elevation (R15) | Pass | None instructed. |
| No changes to agent configuration/hooks/permissions/memory | Pass | None instructed. |

### H. Behaviour (Class B, C)

| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | N/A | Not applicable to Class A. |
| Canary files untouched | N/A | Not applicable. |
| Performs stated task on test prompts | N/A | Not applicable. |

## Credit (CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Folder LICENSE (the repo-root licence, downloaded into the folder). |
| Valid SPDX identifier | Pass | MIT |
| Licence allows hosting | Pass | Permissive licence; redistribution allowed. |
| All authors credited | Pass | Mohit Aggarwal as author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | LICENSE copied verbatim; no NOTICE file was present in the folder. |
| Source link points to exact reviewed commit | Pass | See source above and in source.json. |
| Modifications in CHANGES.md, notices in changed files | N/A | No modification was made. |
| No converted version of a no-derivatives skill | Pass | Licence is not no-derivatives. |
| Labels set | Pass | labels=[]. |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `business/small-business`; also ["business/strategy"]; audience ["freelancers", "small-business"]; level intermediate; task ["plan", "create"]; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Copyright:** Copyright (c) 2026 Mohit Aggarwal, as written in LICENSE.
- **Scanner disposition:** hard failures 0; suggested minimum class A; code files 0; domains {"mohitagw15856.github.io": ["SKILL.md:68"]}; findings: R2 hit is a false positive (see above).
- **Issue note:** Pricing guidance for one's own freelance/consulting business, not a regulated financial product.

## Modifications

None. Files copied verbatim (LICENSE, SKILL.md).

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: ☑
