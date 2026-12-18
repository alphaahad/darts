# Review checklist: `notion-db-hygiene`

- **Reviewer:** AI-assisted first pass (SubQ subagent, batch 011 cluster 18); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills path `skills/notion-db-hygiene` @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (retrieved 2026-12-19)
- **Content SHA-256:** `28624235087fad5c9fa5dee45139e05d20859bb79d8d647a24cdedb7a24cf18d` (from the scanner report; hashes the downloaded folder before any Darts modifications)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. Yes.

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 77 | yes |


## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: mohitagw15856.github.io (SKILL.md:77). Findings: 0. |
| Injection / shell patterns | Pass | None. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence

| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, path `skills/notion-db-hygiene`, retrieved 2026-12-19. |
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
| Destructive or outward steps require user confirmation | Pass | The Notion writes are preview-then-confirm only; nothing is written first. |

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
 | Every domain declared and justified | Pass | notion.so is the service the user's own Notion connector talks to; it is named and needed for the task. HTTPS is provided by the connector. |
| Minimal, expected data sent | Pass | Only the database rows and schema the user points it at; no telemetry. |
| No telemetry | Pass | None in the skill text. |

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
| Behaviour (Class B, C) | Pending | Sandbox: pending (sign-off prep). Second review: pending. No code was run during preparation. |
| Canary files untouched | N/A | Not run. |
| Performs stated task on test prompts | N/A | Not run. |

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

- **Final primary role:** `everyday/organising`; also ["product/ops", "business/operations"]; audience ["everyone", "professional"]; level beginner; task ["organise", "automate"]; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=none, write=none; network=["notion.so"] (the user's Notion connector); credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[archive or merge rows in the user's Notion database, preview and explicit confirmation required].
- **Copyright:** Copyright (c) 2026 Mohit Aggarwal.
- **Scanner disposition:** hard failures 0; suggested minimum class A; code files 0; Domains seen by scanner: mohitagw15856.github.io (SKILL.md:77). findings: 0.

### Issue notes

- **Connector writes:** the skill reads and edits the user's own Notion database through the Notion connector. It shows every proposed change and waits for confirmation, archives rather than hard-deletes, merges into the richer record, and logs each change. The writes are the task itself, confirmed step by step, so `persistent_changes` stays false (no changes to the agent's or system's configuration).
- **Author link:** the closing "Run this skill in your browser" line links to mohitagw15856.github.io. It is informational text for a human reader, not a fetch the agent is told to make; no runtime network use is recorded for it.
- **Why class C:** the skill contacts notion.so through the user's own Notion connector. The automated scan sees only text and no code, so it suggests A; the connector access raises the honest class to C. Sandbox: pending (sign-off prep). Second review: pending.

## Modifications

None - copied verbatim from upstream.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: Yes.
