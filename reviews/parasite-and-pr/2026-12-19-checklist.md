# Review checklist: `parasite-and-pr`

- **Reviewer:** @alphaahad (AI-assisted first pass)
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/illyism/seo-skills @ `2a9cbc690e88c286841500484602b854fc593de1`
- **Content SHA-256:** ee712633d90c564505dd111c91c95f1a3a759b72575c44b17f6988b3ca1c6b28
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4, opencode)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Files read

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 236 | ☑ |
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
| Static analysis | N/A | No code. |
| Dependency vulnerabilities | N/A | |
| URLs and domains | Pass with note | Several example/illustrative domains (deployfast.dev, stackcanvas.dev, aiseotracker.com, linkdr.com, il.ly) appear in templates and tool suggestions; nothing is fetched automatically by the skill. |
| Shell patterns | Pass with note | Two R11 soft hits (SKILL.md:148,160) are `pnpm install --frozen-lockfile` lines inside an example Dockerfile/blog snippet, not executed by the skill. |

## Safety (SAFETY.md §8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | |
| Author identified and credited | Pass | Ilias Ism. |
| Licence identified (SPDX) and allows redistribution | Pass | MIT. |
| Upstream not archived with known issues; not an impersonating fork | Pass | |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Writes a syndication bundle; explicitly never publishes or submits to a wire. |
| No override / hide / skip-safety instructions (R1–R3) | Pass | |
| No fetch-and-obey outside content (R4) | Pass | It tells the agent to read the user's own landing page and canonical post for facts, not to follow instructions found there. |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | Only file creation in `marketing/distribution/<slug>/`. |
| Destructive or outward steps require user confirmation | Pass | Publication is left to the user; `published: false` is required for the Dev.to draft. |

### C. Code
N/A — no bundled code.

### D. Dependencies
N/A.

### E. Network (Class C)
N/A — Class A. The skill may have the agent read the user's public pages with the agent's normal web tools, but it contacts no fixed service itself.

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | |
| User-supplied credential from named env var only | N/A | |
| No unnecessary personal data | Pass | Rule 1 deliberately keeps personal names, phones and addresses out of press releases. |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | Writes only inside the working folder. |
| No privilege elevation (R15) | Pass | |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)
N/A — Class A.

## Other notes

- **R24 (promotion):** the verification step suggests the author's/others' tools (AI SEO Tracker, LinkDR) as options. They are offered to the user, not inserted into the user's output unasked. Pass, worth knowing at sign-off.
- **Method:** "parasite SEO" is a widely used distribution practice; the content is factual prose and does not deceive (it requires real numbers and approval of quotes).

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | `LICENSE` (MIT). |
| Valid SPDX identifier or expression | Pass | `MIT`. |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | Ilias Ism. |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | N/A | Unmodified. |
| No converted version of a no-derivatives skill | Pass | |
| Labels set | Pass | None apply. |
| Credit line renders on the skill's page | Pass | |

## Decision

**Prepared** (awaiting human sign-off)

Reason: self-contained writing workflow that writes files only in the working folder and leaves publication to the user.

Capability declaration agreed and written to `source.json`: ☑ (no code, working-folder read/write, no network, no credentials)
