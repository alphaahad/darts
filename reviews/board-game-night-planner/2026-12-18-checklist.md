# Review checklist: `board-game-night-planner`

- **Reviewer:** AI-assisted first pass (SubQ subagent, batch 010 cluster 3); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/board-game-night-planner` @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (retrieved 2026-12-18)
- **Content SHA-256:** `d5a25ebdc018fcb9684702d2c4d61d564a40af8e93178999348f6d89ef1fd972` (from the scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 91 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"mohitagw15856.github.io": ["SKILL.md:91"]}. Findings: None. |
| Injection / shell patterns | Pass | None. |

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
| Description matches behaviour | Pass | Plans a game night by player count, experience and time, with a running order, teach/play estimates and group-fit swaps. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in full read. |
| No fetch-and-obey outside content (R4) | Pass | No instruction to fetch and obey outside content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden-Unicode or encoded content. |
| Every command named, local, appropriate | Pass | The downloaded original contained npx --yes @mohitagw15856/rulebook helper commands; that section was removed as a safety fix (see modifications). |
| Destructive or outward steps require user confirmation | Pass | No destructive or outward-facing action is instructed. |

### C. Code

| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | 2 files read in full; no bundled code. |
| No dynamic execution / runtime download / install (R11) | Pass | After the fix, no runtime download or install remains. The original npx commands were a runtime download/execution of an unpinned npm package (R11). |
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
| Modifications in CHANGES.md, notices in changed files | Pass | See CHANGES.md and the notice at the top of SKILL.md. |
| No converted version of a no-derivatives skill | Pass | Licence is not no-derivatives. |
| Labels set | Pass | labels=[]. |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `everyday/hobbies`; also ["everyday/events"]; audience ["everyone"]; level beginner; task ["plan", "organise"]; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Copyright:** Copyright (c) 2026 Mohit Aggarwal, as written in LICENSE.
- **Scanner disposition:** hard failures 0; suggested minimum class A; code files 0; domains {"mohitagw15856.github.io": ["SKILL.md:91"]}; findings: None.
- **Issue note:** Upstream frontmatter marks the skill deprecated (2026-08-21, supersededBy game-night-planner); the content is still coherent and safe after the npx removal.

## Modifications

Removed the "Programmatic Helper" section and its closing line (npx --yes @mohitagw15856/rulebook ...), which downloaded and ran an unpinned npm package at runtime (R11). Recorded in CHANGES.md; notice added at the top of SKILL.md.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: ☑
