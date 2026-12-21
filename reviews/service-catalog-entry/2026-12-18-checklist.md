# Review checklist: `service-catalog-entry`

- **Reviewer:** AI-assisted first pass (Darts Batch 010), human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`
- **Source path:** `skills/service-catalog-entry`
- **Content SHA-256:** `0737307992d36ed3bb9553eeb29d1e506ee83c0ca400979bfab4bb5219004d22`
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, OpenCode)
- **Reviewer independence:** the reviewer did not write or contribute to this skill. ☑

## Files read

| File | Read in full |
|---|---|
| `LICENSE` | ☑ |
| `SKILL.md` | ☑ |

## Automated scan (SAFETY.md §9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 files, all text, no binaries, archives or symlinks |
| Hidden Unicode | Pass | none found |
| Encoded / high-entropy content | Pass | none found |
| Injection patterns | Pass - no injection patterns | |
| Hidden markup | Pass | none found |
| Secrets | Pass | none found |
| Static analysis | N/A | no code files |
| Dependency vulnerabilities | N/A | no bundled dependencies |
| URLs and domains | Pass | mohitagw15856.github.io appears only in the "Run this skill in your browser" footer link; the skill does not instruct the agent to fetch it. Network: [] |
| Shell patterns | Soft hits, dispositioned below | |

### Soft-finding disposition

R11 (shell-pattern, 2 hits): the lines are placeholder rows in a documentation template (`pip install [package-name]`, `npm install @[org]/[package]`). They name no real package and the skill instructs no installation.

## Safety (SAFETY.md §8)

### A. Provenance and licence

| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | `37d4b5baaccd` at 2026-12-18 |
| Author identified and credited | Pass | Mohit Aggarwal |
| Licence identified (SPDX) and allows redistribution | Pass | MIT, `LICENSE` |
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
| Labels set | Pass | none |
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

## Re-grade, 2026-12-21

Re-graded under the 2026-12-21 rule (network through the agent's own tools): kept **Class A**. The matches are documentation or code examples for the user's own application, or local commands; the agent does not change remote state or use user credentials as part of the skill.
