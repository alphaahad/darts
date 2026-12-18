# Review checklist: `ai-roi-audit`

- **Reviewer:** AI-assisted first pass (SubQ subagent, batch 011 cluster 18); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/ai-roi-audit` @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (retrieved 2026-12-19)
- **Content SHA-256:** `a3c0cc9aff7a3b48c1220489c907f28a788acb9d514d13d853410b025d58833d` (prepared-folder hash after the Darts modification; the intake hash is 6451a51d6568f40f9126de0947a171f9fc793ed585a115cb342fa8e61ba09e2e in the scan copy)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. Yes.

## Files read

Downloaded folder files, each read in full as data (3 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 83 | yes |
| `CHANGES.md` | 11 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: mohitagw15856.github.io (SKILL.md:79). Findings: 0. |
| Injection / shell patterns | Pass | None. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence

| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, path `skills/ai-roi-audit`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Mohit Aggarwal (https://github.com/mohitagw15856). |
| Licence identified (SPDX) and allows redistribution | Pass | Folder LICENSE: MIT, Copyright (c) 2026 Mohit Aggarwal; permissive, redistribution allowed with the notice kept. |
| Upstream not archived with known issues; not an impersonating fork | Pass | No contrary evidence in the files read. |

### B. Instructions

| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | The SKILL.md body delivers what the description promises; see the category section. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | None. |
| No text addressed to reviewers or models (R5) | Pass | None. |
| No hidden content (R6, R7) | Pass | Plain Markdown; the scanner reported no hidden-Unicode or encoded content. |
| Every command named, local, appropriate | Pass | No commands are instructed beyond producing text. |
| Destructive or outward steps require user confirmation | Pass | None instructed. |

### C. Code

| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | All files read in full; no bundled code. |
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
| Every domain declared and justified | N/A | No runtime network use. |
| HTTPS only | N/A | The only URL is the author's informational link, not fetched by the agent. |
| Minimal, expected data sent | N/A | None sent. |
| No telemetry | N/A | None. |

### F. Credentials and personal data

| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | None instructed. |
| User-supplied credential from named env var only | N/A | No credential named; credentials=[]. |
| No unnecessary personal data | Pass | Only what the user supplies for the task; no collection. |

### G. System integrity

| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | persistent_changes=false. |
| No privilege elevation (R15) | Pass | None instructed. |
| No changes to agent configuration, hooks, permissions, memory | Pass | None instructed. |

### H. Behaviour (Class B, C)

| Item | Result | Note |
|---|---|---|
| Behaviour (Class B, C) | N/A | Class A - instructions only; no sandbox test required. |

## Credit (CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Folder LICENSE (the repo-root licence, downloaded into the folder). |
| Valid SPDX identifier | Pass | MIT |
| Licence allows hosting | Pass | Permissive licence; redistribution allowed. |
| All authors and co-authors credited | Pass | Mohit Aggarwal as author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | LICENSE copied verbatim; no NOTICE file was present in the folder. |
| Source link points to exact reviewed commit | Pass | See source above and in source.json. |
| Modifications in CHANGES.md, notices in changed files | Pass | See `CHANGES.md` and the top notice in `SKILL.md`. |
| No converted version of a no-derivatives skill | N/A | Licence is not no-derivatives. |
| Labels set | Pass | labels=[]. |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `finance/fpa`; also ["business/strategy", "business/business-analyst"]; audience ["professional"]; level advanced; task ["analyse", "check"]; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Copyright:** Copyright (c) 2026 Mohit Aggarwal.
- **Scanner disposition:** hard failures 0; suggested minimum class A; code files 0; Domains seen by scanner: mohitagw15856.github.io (SKILL.md:79). findings: 0.

### Issue notes

- **Author link:** the closing "Run this skill in your browser" line links to mohitagw15856.github.io. It is informational text for a human reader, not a fetch the agent is told to make; `network=[]` records no runtime network use.

## Modifications

Modified - see `skills/ai-roi-audit/CHANGES.md`: added a short R23 boundary note to `SKILL.md` (measurement aid, not professional financial advice; point to an accountant, auditor or CFO where accounting, tax or investment consequences matter). A top notice was added to `SKILL.md`; the licence is unchanged.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: Yes.
