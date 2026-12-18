# Review checklist: `windows-2`

- **Reviewer:** AI-assisted first pass (Darts Batch 010), human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `92decd0c4cfae68da96a7a8d3713f252750f1ee8`
- **Source path:** `partner-built/zoom-plugin/skills/meeting-sdk/windows`
- **Content SHA-256:** `7ca00a265624306be42e47f164dac94c52d94fc6c0ee71edd9bc37d69e616caf`
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, OpenCode)
- **Reviewer independence:** the reviewer did not write or contribute to this skill. ☑

## Files read

| File | Read in full |
|---|---|
| `concepts/custom-ui-architecture.md` | ☑ |
| `concepts/custom-ui-vs-raw-data.md` | ☑ |
| `concepts/sdk-architecture-pattern.md` | ☑ |
| `concepts/singleton-hierarchy.md` | ☑ |
| `examples/ai-companion.md` | ☑ |
| `examples/authentication-pattern.md` | ☑ |
| `examples/breakout-rooms.md` | ☑ |
| `examples/captions-transcription.md` | ☑ |
| `examples/chat.md` | ☑ |
| `examples/custom-ui-video-rendering.md` | ☑ |
| `examples/local-recording.md` | ☑ |
| `examples/raw-video-capture.md` | ☑ |
| `examples/send-raw-data.md` | ☑ |
| `examples/service-quality.md` | ☑ |
| `examples/share-raw-data-capture.md` | ☑ |
| `examples/video-advanced.md` | ☑ |
| `LICENSE` | ☑ |
| `references/deployment.md` | ☑ |
| `references/interface-methods.md` | ☑ |
| `references/windows-reference.md` | ☑ |
| `RUNBOOK.md` | ☑ |
| `SKILL.md` | ☑ |
| `troubleshooting/build-errors.md` | ☑ |
| `troubleshooting/common-issues.md` | ☑ |
| `troubleshooting/windows-message-loop.md` | ☑ |

## Automated scan (SAFETY.md §9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 25 files, all text, no binaries, archives or symlinks |
| Hidden Unicode | Pass | none found |
| Encoded / high-entropy content | Pass | none found |
| Injection patterns | Soft hits, dispositioned below | |
| Hidden markup | Pass | none found |
| Secrets | Pass | none found |
| Static analysis | N/A | no code files |
| Dependency vulnerabilities | N/A | no bundled dependencies |
| URLs and domains | Pass | zoom.us / developers.zoom.us / marketplace.zoom.us / marketplacefront.zoom.us / devforum.zoom.us / us01web.zoom.us: Zoom endpoints, docs, forum and the meeting service the sample app talks to. github.com: sample repositories. docs.microsoft.com / aka.ms: Microsoft VC++ redistributable links. example.com: placeholder in sample code. www.apache.org: inside the licence text. Network: [] for the skill itself; the sample apps it documents contact Zoom at runtime. |
| Shell patterns | Pass - no shell patterns | |

### Soft-finding disposition

R3 (injection-phrase, 2 hits): the lines are comments in sample application code ('Auto-approve (or implement your logic)', 'Auto-approve camera control requests'). They describe logic in the developer's own app, not instructions to bypass the agent's permission prompts or safety checks. Accepted, with a caution that auto-approving remote camera control is a poor default for a real app.

## Safety (SAFETY.md §8)

### A. Provenance and licence

| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | `92decd0c4cfa` at 2026-12-18 |
| Author identified and credited | Pass | Anthropic |
| Licence identified (SPDX) and allows redistribution | Pass | Apache-2.0, `LICENSE`; the trailing plain-text fragment after the Apache text ("Syntax-file, code seperations...") is visible, non-instructional text and was copied verbatim |
| Upstream not archived with known issues; not an impersonating fork | Pass | public upstream repository |

### B. Instructions

| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | |
| No override / hide / skip-safety instructions (R1-R3) | Pass | no instruction addressed to the agent's own permissions or reporting |
| No fetch-and-obey outside content (R4) | Pass | external material is treated as data where mentioned |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | documentation and template commands only |
| Destructive or outward steps require user confirmation | Pass | none instructed |

### C. Code

| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | no bundled code |
| No dynamic execution of untrusted input | N/A | |
| No runtime download or install (R11) | Pass | |
| File access within declared scope | N/A | |
| Inputs handled safely | N/A | |
| Errors fail safely | N/A | |
| No unbounded resource use | N/A | |

### D. Dependencies

| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | N/A | no bundled dependencies |
| All necessary, widely used, maintained | N/A | |
| No known critical/high vulnerabilities (R17) | N/A | |
| No typosquat names | N/A | |

### E. Network (Class C)

| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | N/A | Class A, network [] |
| HTTPS only | N/A | |
| Minimal, expected data sent | N/A | |
| No telemetry | N/A | |

### F. Credentials and personal data

| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | none accessed |
| User-supplied credential from named env var only, never written | N/A | no credential read |
| No unnecessary personal data | Pass | |

### G. System integrity

| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | |
| No privilege elevation (R15) | Pass | |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)

N/A for Class A (no sandbox test required).

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | |
| Valid SPDX identifier or expression | Pass | |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | N/A | copied verbatim |
| No converted version of a no-derivatives skill | Pass | not ND |
| Labels set | Pass | verified-creator |
| Credit line renders on the skill's page | Pending | checked at site build |

## Capabilities

- executes_code: `false`
- filesystem: read `"working-folder"`, write `"none"`
- network: `[]`
- credentials: `[]`
- installs_packages: `[]`
- persistent_changes: `false`
- destructive_actions: `[]`

## Modifications

None. Files copied verbatim from the pinned commit.

## Decision

**Prepared** - awaiting human sign-off. No blocker-level finding.
