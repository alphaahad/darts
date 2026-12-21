# Review checklist: `docx-manipulation`

- **Skill:** DOCX Manipulation (`docx-manipulation`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/claude-office-skills/skills @ `9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11` (path `docx-manipulation`, retrieved 2026-12-19)
- **Content SHA-256:** `9ef3eb00757788d52f4c11718451a145e2965741191a80abefb70e49f21150e6` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2026 Claude Office Skills Contributors
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1090 bytes | yes |
| `SKILL.md` | 9449 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: 1 finding, non-hard: R11 on `pip install python-docx` - a user-run prerequisite; the skill never installs it itself.
- Domains found: `docs.microsoft.com`, `github.com`, `python-docx.readthedocs.io`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | Pass | Install lines are user-run prerequisites only, not executed by the skill. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class B - nothing was run in this prep. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`everyday/paperwork` (also: `business/admin`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

The skill produces Python using python-docx, which the agent runs locally. It only reads and writes documents in the working folder, with no network, credentials or persistence. The optional office-mcp tools named in the frontmatter are not required by the body.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
