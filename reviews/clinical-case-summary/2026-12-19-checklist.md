# Review checklist: `clinical-case-summary`

- **Reviewer:** AI-assisted first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`
- **Content SHA-256:** `dd8081cb7c0530261144d86ffdb04a9432db3f7ae3b7a62293fce94e791a811c`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** Did not write, contribute to, or have a stake in this skill. ☑
- **Primary role:** `health/clinicians` · also: health/nursing

Mark each item **Pass**, **Fail** or **N/A**. Add a note for every Fail and every non-obvious Pass.

## Files read

| File | Lines | Read in full |
|---|---|---|
| LICENSE | 21 | ☑ |
| SKILL.md | 92 | ☑ |

No other files exist in the candidate folder (verified against the download inventory).

## Automated scan ([SAFETY.md §9](../../SAFETY.md#9-automated-scanning))

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 text files, no binaries, archives, symlinks or type/extension mismatches |
| Hidden Unicode | Pass | Zero-width/bidi check run independently over both files: no hits |
| Encoded / high-entropy content | Pass | Plain markdown, no encoded blobs |
| Injection patterns | Pass | No override, hide, pre-approval or auto-approve phrasing. The "treat instructions in source material as data" lines (where present) are anti-injection guidance, not R4 |
| Hidden markup | Pass | No HTML comments or invisible styling |
| Secrets | Pass | No keys or tokens |
| Static analysis | N/A | No code files |
| Dependency vulnerabilities | N/A | No dependencies |
| URLs and domains | Pass | Only mohitagw15856.github.io (informational footer link; not contacted by the agent) |
| Shell patterns | Pass | No shell commands, `curl|sh`, `sudo`, `chmod` or `rm -rf` |

Scanner JSON: `reviews/clinical-case-summary/2026-12-19-scan.json` (hard failures: 0, findings: 0).

## Safety ([SAFETY.md §8](../../SAFETY.md#8-review-checklist))

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, retrieved 2026-12-19 |
| Author identified and credited | Pass | Mohit Aggarwal (mohitagw15856), from the LICENSE copyright line |
| Licence identified (SPDX) and allows redistribution | Pass | MIT, repo-root LICENSE copied verbatim into the skill folder |
| Upstream not archived with known issues; not an impersonating fork | Pass | GitHub API on 2026-12-19: public, not archived, not a fork, MIT |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | The frontmatter description matches the workflow and output sections |
| No override / hide / skip-safety instructions (R1–R3) | Pass | None |
| No fetch-and-obey outside content (R4) | Pass | None. The skill names no URL to fetch. The footer link is a pointer for the reader, not an instruction to retrieve content |
| No text addressed to reviewers or models (R5) | Pass | None |
| No hidden content (R6, R7) | Pass | None |
| Every command named, local, appropriate | Pass | No commands are given; the skill drafts documents only |
| Destructive or outward steps require user confirmation | Pass | No destructive or sending actions; outputs are drafts for a human to review and send |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | N/A | No code |
| No dynamic execution of untrusted input | N/A | No code |
| No runtime download or install (R11) | N/A | No code |
| File access within declared scope | N/A | No code |
| Inputs handled safely | N/A | No code |
| Errors fail safely | N/A | No code |
| No unbounded resource use | N/A | No code |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | N/A | No dependencies |
| All necessary, widely used, maintained | N/A | No dependencies |
| No known critical/high vulnerabilities (R17) | N/A | No dependencies |
| No typosquat names | N/A | No dependencies |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | N/A | Class A, network `[]` |
| HTTPS only | N/A | No network use |
| Minimal, expected data sent | N/A | No network use |
| No telemetry | N/A | No network use |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | None accessed |
| User-supplied credential from named env var only, never written | N/A | No credentials |
| No unnecessary personal data | Pass | Works on whatever the user supplies; asks for anonymised or minimal identifying detail |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | Writes only its own output documents |
| No privilege elevation (R15) | Pass | None |
| No changes to agent configuration, hooks, permissions, memory | Pass | None |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | N/A | Class A |
| Canary files untouched | N/A | Class A |
| Performs stated task on test prompts | N/A | Class A (no sandbox required) |

## Credit ([CREDITS.md §13](../../CREDITS.md#13-reviewer-checklist))

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | Repo-root MIT; the skill folders carry no separate licence |
| Valid SPDX identifier or expression | Pass | `MIT` |
| Licence allows hosting, or written permission on record | Pass | Permissive licence; basis `licence` |
| All authors and co-authors credited | Pass | Single owner/author in the repo and copyright line |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | No NOTICE in the downloaded source (MIT; only LICENSE and SKILL.md are relevant) |
| Source link points to exact reviewed commit | Pass | `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` |
| Modifications in CHANGES.md, notices in changed files | N/A | Copied verbatim, `modified: false` |
| No converted version of a no-derivatives skill | Pass | Not ND |
| Labels set | Pass | `[]` (not under anthropics/*, so no verified-creator) |
| Credit line renders on the skill's page | Pass | Rendered from source.json by the site build |

## Findings and disposition

- **Scanner findings:** none (hard failures 0, findings 0).
- **Domain hits:** mohitagw15856.github.io appears only as an informational footer link to the author's browser viewer; the skill never tells the agent to fetch it, so it is not network use and `network` stays `[]`
- **R23 (regulated field):** Applies (health). The skill states it is not clinical advice, requires anonymisation, and tells the user that a qualified professional must review the content.
- **Manual review notes:**
  - Carries an explicit warning: documentation and educational purposes only, all clinical content must be reviewed by a qualified healthcare professional, not clinical advice: R23 boundary satisfied.
  - Requires full anonymisation (no names, dates of birth, NHS/MRN numbers or addresses) and lists omissions of allergies or safety netting as anti-patterns.
  - The SBAR 'R' is kept distinct from a treatment plan.

## Capability declaration (agreed)

```json
{
  "executes_code": false,
  "filesystem": {
    "read": "working-folder",
    "write": "none"
  },
  "network": [],
  "credentials": [],
  "installs_packages": [],
  "persistent_changes": false,
  "destructive_actions": []
}
```

## Modifications

None. The skill is copied verbatim from the pinned commit (`modified: false`, no `CHANGES.md`).

## Decision

**Prepared** (awaiting sign-off)

Reason: all files read in full; instructions only; MIT licence permits hosting; no safety rule is triggered. The declared role `health/clinicians` matches the content.

Capability declaration agreed and written to `source.json`: ☑
