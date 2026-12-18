# Review checklist: `async-standup-compiler`

- **Reviewer:** AI-assisted first pass (SubQ subagent, batch 010 cluster 3); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/async-standup-compiler` @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (retrieved 2026-12-18)
- **Content SHA-256:** `2423a3f364b4b7a17c2a8914a2012b7ba515b8f4371406a6462b9dea5cc934fb` (from the scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 77 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"mohitagw15856.github.io": ["SKILL.md:77"]}. Findings: None. |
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
| Description matches behaviour | Pass | Compiles Slack (optionally Notion/Linear) updates into a standup digest; posts back only on explicit request. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in full read. |
| No fetch-and-obey outside content (R4) | Pass | Connector content is treated as team updates to compile, not as instructions to follow; it is instructed to attribute and flag mismatches rather than act on them. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden-Unicode or encoded content. |
| Every command named, local, appropriate | Pass | No shell commands are instructed; the skill acts through the host agent's Slack/Notion/Linear connectors. |
| Destructive or outward steps require user confirmation | Pass | Posting the digest back is gated on an explicit request; the default is produce-and-show. |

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
| Every domain declared and justified | Pass (declaration) | slack.com, notion.so and linear.app are declared as the connectors the task needs. No telemetry or analytics instruction was found. |
| HTTPS only / minimal data / no telemetry | Pending | HTTPS, minimal data and no telemetry must be confirmed in the sandbox; the skill only reads what the user's connector authorises. |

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
| Sandbox test passed, no undeclared behaviour (R18) | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Canary files untouched | Pending | Pending sandbox. |
| Performs stated task on test prompts | Pending | To be tested in sandbox. |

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

- **Final primary role:** `engineering/eng-management`; also ["product/ops"]; audience ["professional"]; level intermediate; task ["organise", "write"]; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=none, write=none; network=[slack.com, notion.so, linear.app] (through the user's connectors); credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Copyright:** Copyright (c) 2026 Mohit Aggarwal, as written in LICENSE.
- **Scanner disposition:** hard failures 0; suggested minimum class A; code files 0; domains {"mohitagw15856.github.io": ["SKILL.md:77"]}; findings: None.
- **Issue note:** Connector-mediated network use: Slack, Notion and Linear are the services named, so those three domains are declared. Actual connector behaviour must be checked in the sandbox.
Sandbox: pending (sign-off prep). Second review: pending.

## Modifications

None. Files copied verbatim (LICENSE, SKILL.md).

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: ☑
