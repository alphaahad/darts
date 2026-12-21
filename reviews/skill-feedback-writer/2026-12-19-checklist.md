# Review checklist: `skill-feedback-writer`

- **Skill:** Skill Feedback Writer (`skill-feedback-writer`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/topoteretes/cognee @ `b5036bdf3873f182bfbb19baadd50cc7b30c78c8` (path `examples/demos/feedback/skill_feedback_loop/skills/skill-feedback-writer`, retrieved 2026-12-19)
- **Content SHA-256:** `9adceb8ed3f9dae658b2c919a1916274115f2130d403146cb4437e36a6e79e7a` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim); copyright: none stated
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 11344 bytes | yes |
| `SKILL.md` | 816 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: `www.apache.org`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A | No bundled code or external service. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": false, "filesystem": {"read": "none", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`engineering/ml-ai` (also: `engineering/code-review`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

Pure instructions: it reads the evaluated output from the conversation and returns JSON. No tools, files or network. The frontmatter has only a description; the id comes from the folder. Its scoring rules mention other demo skills, which is ordinary content.

## Sign-off

Human sign-off: pending (a named maintainer is required).
