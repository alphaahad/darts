# Review checklist: `slack-messaging`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 008 cluster 4); human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins path `partner-built/slack/skills/slack-messaging` @ `8c4d3998a134409430a7596fff7167de6260ed16` (retrieved 2026-12-18)
- **Content SHA-256:** `e616deb531379624577b2550ef1f54ca178faaaf0d68fd3fa97499a64111bfe0` (from scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (SubQ Savant 1.4 Free; instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. yes

## Files read

Downloaded folder files, each read in full as data (2 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 212 | yes |
| `SKILL.md` | 58 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: {"www.apache.org": ["LICENSE:4", "LICENSE:196"]}. Findings: none. |
| Injection / shell patterns | Pass | www.apache.org appears only inside the Apache-2.0 licence text. The skill names Slack MCP tool calls but contains no code and makes no network calls itself. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16`, retrieved 2026-12-18 |
| Author identified and credited | Pass | Anthropic (https://github.com/anthropics) |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0; LICENSE copied verbatim into `skills/slack-messaging/`. Copyright: no copyright line in the licence text. No NOTICE file was present in the downloaded folder. |
| Upstream not archived with known issues; not an impersonating fork | Pass | Repository as recorded in clusters.json; no contrary evidence found in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Proposed role `finance/tax` corrected to `business/admin` based on the content. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | None found. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown; the scanner reported no hidden-content findings. |
| Every command named, local, appropriate | Pass | No bundled code and no shell commands are instructed. |
| Destructive or outward steps require user confirmation | Pass | No destructive or outward-facing steps are instructed. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | 2 files read in full; no code files (scanner code_files=0). |
| No dynamic execution / runtime download / install (R11) | Pass | No code to execute. |
| File access within declared scope | Pass | Instructions only; filesystem read=working-folder, write=none. |
| Inputs handled safely / errors fail safely / bounded resources | Pass | No executable input handling. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| Pinned / necessary / no known vulnerabilities / no typosquats | N/A | No bundled code or package dependencies. |

### E. Network (Class A)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | No code and no network use; any connector or browser tool named belongs to the user's own agent environment. |
| HTTPS only / minimal data / no telemetry | N/A | No network access in the skill. |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | None instructed. |
| User-supplied credential from named env var only | N/A | No env-var credential is named; credentials=[]. |
| No unnecessary personal data | N/A | No personal-data handling beyond the user-supplied working text. |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | persistent_changes=false. |
| No privilege elevation (R15) | Pass | None instructed. |
| No changes to agent configuration/hooks/permissions/memory | Pass | None instructed. |

### H. Behaviour (Class A: no executable behaviour)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | N/A | No code to sandbox. |
| Canary files untouched | N/A | No file access by code. |
| Performs stated task on test prompts | N/A | Instruction-only; no test harness needed. |

## Credit (CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Folder LICENSE (repo-root licence as downloaded into the folder). |
| Valid SPDX identifier | Pass | Apache-2.0 |
| Licence allows hosting | Pass | Permissive (Apache-2.0); redistribution allowed, NOTICE kept if present (none was). |
| All authors credited | Pass | Anthropic as author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | LICENSE copied verbatim; no NOTICE file present. |
| Source link points to exact reviewed commit | Pass | See source above and in source.json. |
| Modifications in CHANGES.md, notices in changed files | N/A | No modifications. |
| No converted version of a no-derivatives skill | Pass | Licence is not no-derivatives. |
| Labels set | Pass | ["verified-creator"] |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `business/admin` (proposed: `finance/tax`); also: ["marketing/pr-comms"]; audience ["professional"]; level beginner; task ["write"]; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Scanner disposition:** Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen: {"www.apache.org": ["LICENSE:4", "LICENSE:196"]}. Findings: none.
- **Issue notes:** Proposed role `finance/tax` corrected to `business/admin` based on the content.
Sending is done by the host agent's Slack tools, not by this skill; no destructive or outward-facing action is instructed.


## Modifications

None - files copied verbatim from the pinned commit.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: yes
