# Review checklist: `git-workflow`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jezweb/claude-skills @ `1260fa7439b36b18dbf16648ccc7fb44783f6c23`
- **Content SHA-256:** c2a73aee8e70260093c366a3b7f351a7350970f98ad560d918bb829f0be76278
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 152 | ☑ |
| LICENSE (MIT) | 21 | ☑ |

## Automated scan (SAFETY.md §9)

0 hard failures.

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 text files. |
| Hidden Unicode | Pass | None. |
| Encoded / high-entropy content | Pass | None. |
| Injection patterns | Pass | None. |
| Hidden markup | Pass | None. |
| Secrets | Pass | None. |
| Static analysis | N/A | Shell examples only. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass | `claude.com` link in a PR footer. |
| Shell patterns | Pass with note | R13 soft hits at SKILL.md:128-129: `.env` / `.env.local` are entries written into a generated `.gitignore` template. That avoids committing secrets; it does not read them. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Jeremy Dawes. |
| Licence identified (SPDX) and allows redistribution | Pass | MIT. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | PR prep, branch cleanup, conflict resolution, monorepo tags. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | Standard `git`/`gh` commands, explained in context. |
| Destructive or outward steps require user confirmation | Pass with note | `git push` and `gh pr create` are the explicit task when asked to prepare a PR; branch deletion uses `git branch -d` (merged only), never force-push or reset --hard. |

### C. Code
N/A.

### D. Dependencies
N/A.

### E. Network (Class C)
N/A.

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | |
| User-supplied credential from named env var only | N/A | |
| No unnecessary personal data | Pass | |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | Edits only the working repo when asked. |
| No privilege elevation (R15) | Pass | |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)
N/A.

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | `LICENSE` (MIT). |
| Valid SPDX identifier or expression | Pass | `MIT`. |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | Jeremy Dawes. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | N/A | Unmodified. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: practical developer workflow with only safe, standard git commands.

Capability declaration agreed and written to `source.json`: ☑ (no code, working-folder read/write, no network)

## Re-grade, 2026-12-21

Re-graded to **Class C** under the 2026-12-21 rule (the agent changes remote state, publishes, or acts with the user's login/credentials through its own tools). Set to `awaiting-sign-off`: Class C needs a sandbox report with network monitoring and a second review before approval.
