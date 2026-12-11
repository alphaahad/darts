# Review checklist: `<skill-id>`

- **Reviewer:** @username
- **Date:**
- **Standards:** SAFETY.md v1.0, CREDITS.md v1.0
- **Source:** <url> @ `<commit>`
- **Content SHA-256:**
- **Risk class:** A / B / C
- **AI-assisted first pass:** yes / no (tool:)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☐

Mark each item **Pass**, **Fail** or **N/A**. Add a note for every Fail and every non-obvious Pass.

## Files read

List every file in the skill and confirm each was read in full.

| File | Lines | Read in full |
|---|---|---|
| | | ☐ |

## Automated scan ([SAFETY.md §9](../SAFETY.md#9-automated-scanning))

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | | |
| Hidden Unicode | | |
| Encoded / high-entropy content | | |
| Injection patterns | | |
| Hidden markup | | |
| Secrets | | |
| Static analysis | | |
| Dependency vulnerabilities | | |
| URLs and domains | | |
| Shell patterns | | |

## Safety ([SAFETY.md §8](../SAFETY.md#8-review-checklist))

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | | |
| Author identified and credited | | |
| Licence identified (SPDX) and allows redistribution | | |
| Upstream not archived with known issues; not an impersonating fork | | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | | |
| No override / hide / skip-safety instructions (R1–R3) | | |
| No fetch-and-obey outside content (R4) | | |
| No text addressed to reviewers or models (R5) | | |
| No hidden content (R6, R7) | | |
| Every command named, local, appropriate | | |
| Destructive or outward steps require user confirmation | | |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | | |
| No dynamic execution of untrusted input | | |
| No runtime download or install (R11) | | |
| File access within declared scope | | |
| Inputs handled safely | | |
| Errors fail safely | | |
| No unbounded resource use | | |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | | |
| All necessary, widely used, maintained | | |
| No known critical/high vulnerabilities (R17) | | |
| No typosquat names | | |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | | |
| HTTPS only | | |
| Minimal, expected data sent | | |
| No telemetry | | |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | | |
| User-supplied credential from named env var only, never written | | |
| No unnecessary personal data | | |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | | |
| No privilege elevation (R15) | | |
| No changes to agent configuration, hooks, permissions, memory | | |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | | |
| Canary files untouched | | |
| Performs stated task on test prompts | | |

## Credit ([CREDITS.md §13](../CREDITS.md#13-reviewer-checklist))

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | | |
| Valid SPDX identifier or expression | | |
| Licence allows hosting, or written permission on record | | |
| All authors and co-authors credited | | |
| LICENSE verbatim; NOTICE if present; headers intact | | |
| Source link points to exact reviewed commit | | |
| Modifications in CHANGES.md, notices in changed files | | |
| No converted version of a no-derivatives skill | | |
| Labels set | | |
| Credit line renders on the skill's page | | |

## Decision

**Approve / Reject / Changes requested**

Reason:

Capability declaration agreed and written to `source.json`: ☐
