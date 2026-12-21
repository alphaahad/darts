# Review checklist: `golang-naming`

- **Skill:** Go Naming Conventions (`golang-naming`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/samber/cc-skills-golang @ `545e9d9aaf00df6a5ac8ff6c7bb3f977a6621bbf` (path `skills/golang-naming`, retrieved 2026-12-19)
- **Content SHA-256:** `c57b635959a4cf288a04b4cb7175ac4d761c79c96c29f0b81546689b380aea0c` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2026 Samuel Berthe
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1070 bytes | yes |
| `SKILL.md` | 12548 bytes | yes |
| `evals/evals.json` | 28703 bytes | yes |
| `references/functions-methods.md` | 4318 bytes | yes |
| `references/identifiers.md` | 5577 bytes | yes |
| `references/packages-files.md` | 3049 bytes | yes |
| `references/testing.md` | 1263 bytes | yes |
| `references/types-errors.md` | 4656 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: `github.com`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A | No bundled code or external service. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`engineering/backend` (also: `engineering/code-review`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

Guidance and reference files only; the `evals/evals.json` file is test data. `github.com` appears once as the author's homepage link, not as an endpoint the skill contacts. Bash tool hints in the frontmatter are for a user's `go`/`golangci-lint` commands, not for this skill to run.

## Sign-off

Human sign-off: pending (a named maintainer is required).
