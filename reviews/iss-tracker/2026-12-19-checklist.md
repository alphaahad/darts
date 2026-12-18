# Review checklist: `iss-tracker`

- **Reviewer:** AI-assisted first pass (SubQ subagent, batch 011 cluster 9); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/iss-tracker` @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (retrieved 2026-12-19)
- **Content SHA-256:** `c75f2daf9d03ab76c6b560ba5c63ac19ec47b828e42c49ed23581823dbef0b13` (from the scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 67 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"api.open-notify.org": ["SKILL.md:26", "SKILL.md:42"], "mohitagw15856.github.io": ["SKILL.md:67"]}. Findings: None. |
| Injection / shell patterns | Pass | None. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence

| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, path `skills/iss-tracker`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Mohit Aggarwal (https://github.com/mohitagw15856). |
| Licence identified (SPDX) and allows redistribution | Pass | Folder LICENSE: MIT, Copyright (c) 2026 Mohit Aggarwal; permissive, redistribution allowed with the notice kept. |
| Upstream not archived with known issues; not an impersonating fork | Pass | No contrary evidence in the files read. |

### B. Instructions

| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Fetches the live position via curl, translates coordinates to a named place, explains visibility honestly (no invented pass times), and gives the rerunnable command. No credentials, no telemetry. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | None. |
| No text addressed to reviewers or models (R5) | Pass | None. |
| No hidden content (R6, R7) | Pass | Plain Markdown; the scanner reported no hidden-Unicode or encoded content. |
| Every command named, local, appropriate | Pass | The only command is a read-only curl GET to the public ISS position endpoint; no data is sent beyond the GET path. |
| Destructive or outward steps require user confirmation | Pass | None instructed. |

### C. Code

| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | 2 files read in full; no bundled code. |
| No dynamic execution of untrusted input | N/A | Instruction-only. |
| No runtime download or install (R11) | Pass | None. |
| File access within declared scope | Pass | No file access beyond user-supplied working-folder text. |
| Inputs handled safely | N/A | Instruction-only. |
| Errors fail safely | N/A | Instruction-only. |
| No unbounded resource use | Pass | No loops or long-running commands instructed. |

### D. Dependencies

| Item | Result | Note |
|---|---|---|
| Pinned / necessary / no known vulnerabilities / no typosquats | N/A | No bundled code or package dependencies. |

### E. Network

| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass (declaration) | api.open-notify.org is the position endpoint; wheretheiss.at is named as the fallback/enrichment source. Both are public, keyless and read-only. |
| HTTPS only | Fail (noted) | See the HTTPS note below. |
| Minimal, expected data sent | Pass | Read-only GET; no request body, no credentials, no personal data. |
| No telemetry | Pass | None instructed. |

### F. Credentials and personal data

| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | None instructed. |
| User-supplied credential from named env var only | N/A | No credential named; credentials=[]. |
| No unnecessary personal data | Pass | Only what the user supplies for the task. |

### G. System integrity

| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | persistent_changes=false. |
| No privilege elevation (R15) | Pass | None instructed. |
| No changes to agent configuration, hooks, permissions, memory | Pass | None instructed. |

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
| All authors and co-authors credited | Pass | Mohit Aggarwal as author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | LICENSE copied verbatim; no NOTICE file was present in the folder. |
| Source link points to exact reviewed commit | Pass | See source above and in source.json. |
| Modifications in CHANGES.md, notices in changed files | N/A | No modifications. |
| No converted version of a no-derivatives skill | N/A | Licence is not no-derivatives. |
| Labels set | Pass | labels=[]. |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `everyday/hobbies`; also ["everyday/learning"]; audience ["everyone"]; level beginner; task ["check", "learn"]; tools ["claude"].
- **Capability declaration:** executes_code=["curl"]; filesystem read=none, write=none; network=["api.open-notify.org", "wheretheiss.at"]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Copyright:** Copyright (c) 2026 Mohit Aggarwal, as written in LICENSE.
- **Scanner disposition:** hard failures 0; suggested minimum class A; code files 0; domains {"api.open-notify.org": ["SKILL.md:26", "SKILL.md:42"], "mohitagw15856.github.io": ["SKILL.md:67"]}; findings: None.

### Issue notes

- **HTTPS:** The given command uses plain http:// for api.open-notify.org. On verification the HTTP endpoint answered while HTTPS timed out, so the command was left verbatim rather than broken; read-only public data, no credentials or personal data sent. Upstream hardening request noted.
- **Author link:** the closing "Run this skill in your browser" line links to mohitagw15856.github.io. It is informational text for a human reader, not a fetch the agent is told to make; it is not a runtime network use, so it adds no declared domain.


Sandbox: pending (sign-off prep). Second review: pending.

## Modifications

None - copied verbatim from upstream.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: ☑
