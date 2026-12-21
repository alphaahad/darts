# Review checklist: `wowerpoint`

- **Skill:** Wowerpoint (`wowerpoint`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/thedotmack/claude-mem @ `485dbf63eb77f73b29a8ba2e43a87ca2f6624bb8` (path `plugin/skills/wowerpoint`, retrieved 2026-12-19)
- **Content SHA-256:** `ed937a3c645fed2fa226293bdad510957293a2be61e6c6f4ec06c2730e8e9108` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim); copyright: none stated
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 11358 bytes | yes |
| `SKILL.md` | 3776 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: `notebooklm.google.com`, `www.apache.org`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | Pass | Declared domains: notebooklm.google.com - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": "none"}, "network": ["notebooklm.google.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`design/presentations` (also: none)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

The notebooklm CLI talks to Google NotebookLM over the user's OAuth login; the skill warns to confirm before uploading sensitive documents. `uv tool install notebooklm-py` is a user-run prerequisite (unpinned) and is never executed by the skill. `jq` and Playwright are also user prerequisites.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
