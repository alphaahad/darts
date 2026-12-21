# Review checklist: `saas-landing-builder`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 7); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ekinciio/saas-growth-marketing-skills path `skills/saas-landing-builder` @ `c6eb6b21ef58e0888d35060c5e54e8b2aaf9b43c` (retrieved 2026-12-19)
- **Content SHA-256:** `c493b56819d46d9f1266aaead97cdcd4b88f1d6f0b655aac54d8bb7220549c93` (from the scanner report) - pins the reviewed upstream content; the hosted copy has the documented modifications
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **AI-assisted first pass:** yes (skill content treated as untrusted data; no candidate code was run, imported or installed)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `references/copy-frameworks.md` | 221 | yes |
| `references/landing-page-anatomy.md` | 285 | yes |
| `scripts/page_structure_analyzer.py` | 631 | yes |
| `SKILL.md` | 251 | yes |

## Automated scan (SAFETY.md section 9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 5 files, all plain text; no binaries, archives, symlinks or oversized files. |
| Hidden Unicode / encoded content / hidden markup | Pass | No findings. |
| Injection patterns | Pass | No findings. |
| Secrets | Pass | No committed keys or tokens. |
| Static analysis | Pass | 1 code file(s), 631 lines, read in full; see Code below. |
| Dependency vulnerabilities | Pass | requests and beautifulsoup4, pinned to exact versions in the install hint. |
| URLs and domains | Pass | Scanner saw: example.com. The analyzer contacts only the URL the user asks it to analyse (arbitrary host), so no fixed domain can be declared; `example.com` appears only in usage examples. Risk class C reflects that network capability and the sandbox must confirm only the user-supplied URL is contacted. |
| Shell patterns | Pass | Findings: R11 shell-pattern at scripts/page_structure_analyzer.py:32 (non-hard) - explained below. Scanner R11 hit at `scripts/page_structure_analyzer.py:32` was the unpinned `pip install requests beautifulsoup4` hint; it was pinned to `requests==2.34.2 beautifulsoup4==4.15.0` (CHANGES.md). The script never installs anything itself. |

## Safety (SAFETY.md section 8)

### A. Provenance and licence
| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | https://github.com/ekinciio/saas-growth-marketing-skills @ `c6eb6b21ef58e0888d35060c5e54e8b2aaf9b43c`, retrieved 2026-12-19. |
| Author identified and credited | Pass | Mustafa Ekinci (https://github.com/ekinciio, via the GitHub API). |
| Licence identified (SPDX) and allows redistribution | Pass | MIT; `LICENSE` copied verbatim. Copyright (c) 2026 Mustafa Ekinci. No NOTICE file upstream. |
| Upstream not archived with known issues; not an impersonating fork | Pass | The repository is the one recorded in the batch selection; no contrary evidence in the files read. |

### B. Instructions
| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | Landing-page build/review workflow with a bundled Python analyzer. The analyzer fetches the page URL the user supplies (or reads a saved HTML file) and parses it; no other endpoint is contacted. Reports are saved as markdown files in the working folder. The dependency install hint was pinned to exact versions during review. |
| No override / hide / skip-safety instructions (R1-R3) | Pass | None found in the full read. |
| No fetch-and-obey outside content (R4) | Pass | Nothing tells the agent to follow instructions found in fetched or user content. |
| No text addressed to reviewers or models (R5) | Pass | None found. |
| No hidden content (R6, R7) | Pass | Plain Markdown only; the scanner reported no hidden content. |
| Every command named, local, appropriate | Pass | Local `python` running the bundled analyzer; it does one HTTPS GET of the user-supplied URL. |
| Destructive or outward steps require user confirmation | Pass | No destructive action; the only write is its own report file, overwritten by design as documented. |

### C. Code
| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | Read in full: fetch_page does one requests.get on the user-supplied URL; load_source reads a local HTML file; detection and report code is local string matching and JSON output. No eval, no subprocess, no credential access. |
| No dynamic execution of untrusted input | Pass | No eval/exec of fetched content; see above. |
| No runtime download or install (R11) | Pass | Scanner R11 hit at `scripts/page_structure_analyzer.py:32` was the unpinned `pip install requests beautifulsoup4` hint; it was pinned to `requests==2.34.2 beautifulsoup4==4.15.0` (CHANGES.md). The script never installs anything itself. |
| File access within declared scope | Pass | Reads a saved HTML file or the fetched page; writes its markdown reports into the working folder. |
| Inputs handled safely / errors fail safely / bounded resources | Pass | Timeout on the request, errors caught and printed; no shell or path injection surface beyond the user-supplied URL, which is the tool's purpose. |

### D. Dependencies
| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | Pass | requests and beautifulsoup4, pinned to exact versions in the install hint. |
| All necessary, widely used, maintained | N/A | See above. |
| No known critical/high vulnerabilities (R17) | N/A | No bundled dependency. |
| No typosquat names | N/A | See above. |

### E. Network (Class C)
| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | The analyzer contacts only the URL the user asks it to analyse (arbitrary host), so no fixed domain can be declared; `example.com` appears only in usage examples. Risk class C reflects that network capability and the sandbox must confirm only the user-supplied URL is contacted. |
| HTTPS only | Pass | Every URL in the file is https. |
| Minimal, expected data sent | Pass | Only the HTTP request for the user-supplied page URL; nothing else is sent. |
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
| No persistent changes outside working folder (R14) | Pass | None instructed. |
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
| `executes_code` | `["python"]` |
| `filesystem.read` | `"working-folder"` |
| `filesystem.write` | `"working-folder"` |
| `network` | `[]` |
| `credentials` | `[]` |
| `installs_packages` | `["requests==2.34.2", "beautifulsoup4==4.15.0"]` |
| `persistent_changes` | `false` |
| `destructive_actions` | `[]` |

## Modifications

- `scripts/page_structure_analyzer.py`: pinned the dependency install hint to `requests==2.34.2 beautifulsoup4==4.15.0` (R11). See `CHANGES.md`.

## Decision

**Prepared** - awaiting human sign-off.
