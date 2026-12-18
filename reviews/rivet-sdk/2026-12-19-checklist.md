# Review checklist: `rivet-sdk`

- **Reviewer:** AI-assisted first pass (SubQ subagent, batch 011 cluster 15); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins path `partner-built/zoom-plugin/skills/rivet-sdk` @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (retrieved 2026-12-19)
- **Content SHA-256:** `8c2e36361df7c28e35b7ceac58e201e3d62fa75dab7169c1d05b18c5c1f5f840` (from the scanner report; hashes the downloaded folder before any Darts modifications)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (AI reviewer instructed to treat skill content as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. Yes.

## Files read

Downloaded folder files, each read in full as data (14 files):

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 212 | yes |
| `SKILL.md` | 99 | yes |
| `RUNBOOK.md` | 70 | yes |
| `concepts/architecture-and-lifecycle.md` | 82 | yes |
| `examples/getting-started-pattern.md` | 43 | yes |
| `examples/multi-client-pattern.md` | 53 | yes |
| `references/environment-variables.md` | 44 | yes |
| `references/rivet-reference-map.md` | 41 | yes |
| `references/samples-validation.md` | 41 | yes |
| `references/source-map.md` | 19 | yes |
| `references/versioning-and-compatibility.md` | 32 | yes |
| `rivet-sdk.md` | 15 | yes |
| `scenarios/high-level-scenarios.md` | 60 | yes |
| `troubleshooting/common-issues.md` | 51 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| Inventory / hidden Unicode / encoded / secrets / static | Pass | Hard failures: 0. Suggested minimum class: A. Code files: 0. Domains seen by scanner: developers.zoom.us (RUNBOOK.md:63;RUNBOOK.md:64;SKILL.md:29;SKILL.md:30;references/rivet-reference-map.md:5) | github.com (SKILL.md:34;SKILL.md:35;SKILL.md:36;SKILL.md:37;references/rivet-reference-map.md:38) | www.apache.org (LICENSE:4;LICENSE:196) | zoom.github.io (RUNBOOK.md:65;SKILL.md:31;references/rivet-reference-map.md:7). Findings: 3. |
| Injection / shell patterns | Pass | None. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence

| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918`, path `partner-built/zoom-plugin/skills/rivet-sdk`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Anthropic (https://github.com/anthropics). |
| Licence identified (SPDX) and allows redistribution | Pass | Folder LICENSE: Apache-2.0 (no filled copyright line, no NOTICE file); permissive, redistribution allowed with the licence kept and changes marked. |
| Upstream not archived with known issues; not an impersonating fork | Pass | No contrary evidence in the files read. |

### B. Instructions

| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | It is a documentation-only reference: architecture and lifecycle, scenarios, example patterns, env-var naming, a runbook and troubleshooting, with no executable files and no commands instructed. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | None. |
| No text addressed to reviewers or models (R5) | Pass | None. |
| No hidden content (R6, R7) | Pass | Plain Markdown; the scanner reported no hidden-Unicode or encoded content. |
| Every command named, local, appropriate | Pass | No commands are instructed beyond producing text. |
| Destructive or outward steps require user confirmation | Pass | None instructed. |

### C. Code

| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | 14 files read in full; no bundled code. |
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
| Every domain declared and justified | N/A | No runtime network use. developers.zoom.us, zoom.github.io, github.com and www.apache.org are documentation/sample links in the text, not fetches instructed to the agent. |
| HTTPS only | Pass | Every URL in the text is https. |
| Minimal, expected data sent | N/A | None sent by the skill. |
| No telemetry | Pass | None. |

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
| Valid SPDX identifier | Pass | Apache-2.0 |
| Licence allows hosting | Pass | Permissive licence; redistribution allowed. |
| All authors and co-authors credited | Pass | Anthropic as author. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | LICENSE copied verbatim; no NOTICE file was present in the folder. |
| Source link points to exact reviewed commit | Pass | See source above and in source.json. |
| Modifications in CHANGES.md, notices in changed files | N/A | No modifications. |
| No converted version of a no-derivatives skill | N/A | Licence is not no-derivatives. |
| Labels set | Pass | verified-creator (anthropics/* upstream). |
| Credit line renders on the skill's page | Pass | Recorded in source.json for site generation. |

## Category and capabilities

- **Final primary role:** `engineering/backend`; also ["engineering/fullstack"]; audience ["professional"]; level intermediate; task ["build"]; tools ["claude"].
- **Capability declaration:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Copyright:** null (no filled copyright line in the licence text).
- **Scanner disposition:** hard failures 0; suggested minimum class A; code files 0; domains developers.zoom.us (RUNBOOK.md:63;RUNBOOK.md:64;SKILL.md:29;SKILL.md:30;references/rivet-reference-map.md:5) | github.com (SKILL.md:34;SKILL.md:35;SKILL.md:36;SKILL.md:37;references/rivet-reference-map.md:38) | www.apache.org (LICENSE:4;LICENSE:196) | zoom.github.io (RUNBOOK.md:65;SKILL.md:31;references/rivet-reference-map.md:7); findings: 3.

### Issue notes

- **Licence:** folder LICENSE is the Apache-2.0 text; it carries an odd trailing fragment after the appendix (lines 205-212) that is not part of the licence grant. It is copied verbatim, no NOTICE file was present, and no copyright line is filled in, so copyright is null.
- **Scanner .env hits:** three non-hard R13 'credential-path' findings for `.env` mentions in SKILL.md and references/environment-variables.md. They are documentation of environment-variable names a developer sets in the app being built; the skill itself reads no `.env` file and no credential, so credentials=[].
- **Domains:** developers.zoom.us, zoom.github.io, github.com and www.apache.org appear only as documentation and sample links in the text (plus the licence URL). The agent is not told to fetch them, so network=[] records no runtime network use.
- **Verified creator label:** the publisher is the official Anthropic account (anthropics/knowledge-work-plugins); this is a credit label, not a safety pass.

## Modifications

None - copied verbatim from upstream.

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed and written to `source.json`: Yes.
