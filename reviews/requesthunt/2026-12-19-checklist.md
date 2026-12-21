# Review checklist: `requesthunt`

- **Skill:** RequestHunt (`requesthunt`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/resciencelab/opc-skills @ `c40d8b448e8c4737755413c2f80e6f19673f0ab3` (path `skills/requesthunt`, retrieved 2026-12-19)
- **Content SHA-256:** `182f65f7a09d3031bf827cd6039c99de0d39f7af97bfe30310c9347afb645c9a` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim); copyright: none stated
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `.claude-plugin/plugin.json` | 639 bytes | yes |
| `LICENSE` | 10177 bytes | yes |
| `SKILL.md` | 9577 bytes | yes |
| `examples/calendar-app-research.md` | 9678 bytes | yes |
| `examples/scheduling-tools-research-report.md` | 10572 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: 3 findings, non-hard: R11 on `curl -fsSL https://requesthunt.com/cli | sh` and on the release-binary installer, and an R1 injection-phrase false positive on the word 'override' in an example research report. The installer is fixed as described; the 'override' hit is ordinary product prose ('priority override system').
- Domains found: `github.com`, `requesthunt.com`, `www.apache.org`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | Pass | Install lines are user-run prerequisites only, not executed by the skill. |
| E. Network | Pass | Declared domains: requesthunt.com - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["requesthunt.com"], "credentials": ["REQUESTHUNT_API_KEY"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`product/research` (also: `product/analyst`, `marketing/growth`)

## Findings disposition and modifications

Modified - see `CHANGES.md`. Replaced `curl -fsSL https://requesthunt.com/cli | sh` with a note that the user installs a checksum-verified release, and removed the `requesthunt config set-key` option.

## Notes



The `requesthunt` CLI contacts `requesthunt.com` over HTTPS; the public feedback sources (Reddit, X, GitHub, YouTube, LinkedIn, Amazon) are scraped server-side by RequestHunt, not by this machine. `REQUESTHUNT_API_KEY` is read from the environment and never written. Scraped content is treated as untrusted in the Content Safety section.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
