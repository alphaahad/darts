# Review checklist: `prospect`

- **Reviewer:** AI-assisted first pass (Muse subagent, batch 007 cluster 4); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins path `partner-built/apollo/skills/prospect` @ `8c4d3998a134409430a7596fff7167de6260ed16` (retrieved 2026-12-18)
- **Content SHA-256:** `38bef2f1ad1dcd2b5d26bbf8f4469eb9f40c5797c6032d639b3acc46a7fe79e3` (from scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 212 | yes |
| `SKILL.md` | 90 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"www.apache.org": ["LICENSE:4", "LICENSE:196"]}. Findings: none. Scanner domains are only www.apache.org inside the Apache licence text, not runtime contacts. |
| Injection / shell patterns | Pass | See findings disposition above. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16`, retrieved 2026-12-18 |
| Author identified and credited | Pass | Anthropic (https://github.com/anthropics, via `gh api users/anthropics`) |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0; LICENSE copied verbatim into `skills/prospect/`. No named copyright holder appears in the Apache licence file (only the template placeholder), so copyright is null. No NOTICE file was present in the downloaded folder. |
| Upstream not archived with known issues; not an impersonating fork | Pass | Official/author repository as recorded in clusters.json; no contrary evidence found in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Apollo MCP connector-mediated; no literal runtime domains are stated in SKILL.md, so sandbox review must resolve connector destinations before approval. Original Step 5 told the user the credit cost but did not clearly require waiting for confirmation before revealing personal emails. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in full read. |
| No fetch-and-obey outside content (R4) | Pass | No instruction to fetch and obey outside content; user-supplied material is treated as the subject of the task. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; scanner reported no findings of this type. |
| Every command named, local, appropriate | Pass | No bundled code; no shell commands are instructed. Connector tool names are those of the host agent environment, not code run by the skill. |
| Destructive or outward steps require user confirmation | Pass | Confirmation wording is present and recorded in destructive_actions. |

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
| No credential stores, keys, browser data (R13) | Pass | None instructed. Contact enrichment is the stated purpose of the user-authorised Apollo/Common Room connector; personal-data minimisation is covered by the destructive_actions confirmation gates.  |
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
| Valid SPDX identifier | Pass | Apache-2.0 |
| Licence allows hosting | Pass | Permissive licence; redistribution allowed with notice kept. |
| All authors credited | Pass | Anthropic as author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | LICENSE copied verbatim; no NOTICE file present. |
| Source link points to exact reviewed commit | Pass | See source above and in source.json. |
| Modifications in CHANGES.md, notices in changed files | Pass | Modified - see CHANGES.md and notice at top of SKILL.md. |
| No converted version of a no-derivatives skill | Pass | Licence is not no-derivatives. |
| Labels set | Pass | ['verified-creator'] |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `sales/sdr` (proposed: `everyday/writing-help`); also: ['marketing/email-crm']; audience ['professional']; level intermediate; task ['analyse']; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=none; network=[] (see note); credentials=[] (no env-var credential is named; any service is reached through the user's own authorised connector, if used); installs_packages=[]; persistent_changes=false; destructive_actions=["Enrich leads via Apollo, revealing personal emails or phone numbers and consuming credits (explicit confirmation required after the credit estimate)", "Create Apollo contacts or load a sequence only if the user selects that option"].
- **Scanner disposition:** Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"www.apache.org": ["LICENSE:4", "LICENSE:196"]}. Findings: none. Scanner domains are only www.apache.org inside the Apache licence text, not runtime contacts.
- **Issue note:** Apollo MCP connector-mediated; no literal runtime domains are stated in SKILL.md, so sandbox review must resolve connector destinations before approval. Original Step 5 told the user the credit cost but did not clearly require waiting for confirmation before revealing personal emails.
Sandbox: pending (sign-off prep). Second review: pending.

## Modifications

Step 5 now requires stating the exact credit cost and stopping for explicit user confirmation before any Apollo people-bulk-match enrichment that reveals personal emails.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: ☑
