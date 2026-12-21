# Review checklist: `reddit-serp`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/illyism/seo-skills path `seo/reddit-serp` @ `2a9cbc690e88c286841500484602b854fc593de1` (retrieved 2026-12-19)
- **Content SHA-256:** `ad07d37d160beff1ca0cac5b91368e2d8f02998e328fe1680c05a58062886e46` (from the scanner report)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 185 | yes |
| `LICENSE.md` | 21 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 2 files, all plain text; no binaries, archives, symlinks or oversized files. |
| Hidden Unicode / encoded content / hidden markup | Pass | No findings. |
| Injection patterns | Pass | No findings. |
| Secrets | Pass | No committed keys or tokens. |
| Static analysis | N/A | No code files (scanner code_files=0). |
| Dependency vulnerabilities | N/A | No bundled dependencies. |
| URLs and domains | Pass | Scanner saw: aiseotracker.com, il.ly, www.reddit.com. reddit.com is needed to read threads and subreddit rules; aiseotracker.com is the author's optional MCP service named in the workflow. No other domain is contacted; il.ly is only the metadata source link. |
| Shell patterns | Pass | Findings: none. No npx/curl-to-shell/sudo/rm -rf pattern is instructed. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/illyism/seo-skills @ `2a9cbc690e88c286841500484602b854fc593de1`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Ilias Ism (https://github.com/illyism, via `gh api users/illyism`). |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; `LICENSE.md` copied verbatim. Copyright (c) 2026 Ilias Ism. No NOTICE file upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Instruction-only SEO workflow. It fetches Reddit thread JSON with curl (reddit.com) and may use the author's AI SEO Tracker MCP (aiseotracker.com) or a web search tool; it writes `seo/reddit-serp-queue.md` in the user's repo. The 'Measure' section promotes the author's AI SEO Tracker, but as one optional data source among DataForSEO, Ahrefs and web search, and the link is not inserted into the user's output (SAFETY.md R24 note). Posting, voting and account creation are explicitly left to the user. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | Nothing tells the agent to follow instructions found in fetched or user content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden content. |
| Every command named, local, appropriate | Pass | Only ordinary local commands or host tool names are instructed. |
| Destructive or outward steps require user confirmation | Pass | The skill never posts: replies are written into a queue file for the user to post. No destructive action is instructed. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | No code files are bundled. |
| No dynamic execution of untrusted input | Pass | Instruction-only; no eval/exec of fetched content. |
| No runtime download or install (R11) | Pass | No unpinned runtime download or install is instructed. |
| File access within declared scope | Pass | Reads the user's working folder and writes one queue file into it. |
| Inputs handled safely / errors fail safely / bounded resources | N/A | Instruction-only; no executable input handling. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | N/A | No packages are installed by the skill. |
| All necessary, widely used, maintained | N/A | See above. |
| No known critical/high vulnerabilities (R17) | N/A | No bundled dependency. |
| No typosquat names | N/A | See above. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | reddit.com is needed to read threads and subreddit rules; aiseotracker.com is the author's optional MCP service named in the workflow. No other domain is contacted; il.ly is only the metadata source link. |
| HTTPS only | Pass | Every URL in the file is https. |
| Minimal, expected data sent | Pass | Search queries and thread URLs sent to Reddit (and to the author's MCP only if the user connects it). |
| No telemetry | Pass | No analytics or telemetry endpoint is instructed. |

### F. Credentials and personal data
| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | Nothing reads credential stores, keys or browser data. |
| User-supplied credential from named env var only, never written | N/A | No credential is read. |
| No unnecessary personal data | Pass | No personal data is collected. |

### G. System integrity
| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | No persistent changes; the only write is the queue file in the working folder. |
| No privilege elevation (R15) | Pass | No sudo or admin request. |
| No changes to agent configuration, hooks, permissions, memory | Pass | None instructed. |

### H. Behaviour (Class B, C)
| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | Pending | Sandbox: pending (sign-off prep). |
| Canary files untouched | Pending | Sandbox: pending (sign-off prep). |
| Performs stated task on test prompts | Pending | Sandbox: pending (sign-off prep). |

Sandbox: pending (sign-off prep). Second review: pending.

## Capabilities (declared in source.json)

| Capability | Value |
|---|---|
| `executes_code` | `false` |
| `filesystem.read` | `"working-folder"` |
| `filesystem.write` | `"working-folder"` |
| `network` | `["reddit.com", "aiseotracker.com"]` |
| `credentials` | `[]` |
| `installs_packages` | `[]` |
| `persistent_changes` | `false` |
| `destructive_actions` | `[]` |

## Modifications

None - copied verbatim.

## Decision

**Prepared** - awaiting human sign-off.
