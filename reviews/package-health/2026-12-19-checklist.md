# Review checklist: `package-health`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/package-health`)
- **Content SHA-256:** `84c50a01cae12c25c322a69c6642b884fc282e6c6a96da363325f32d9213cc33` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 5486 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `registry.npmjs.org`, `api.npmjs.org`, `pypi.org`, `pypistats.org` (keyless HTTPS registry reads named in the instructions), plus `mohitagw15856.github.io` (promotional browser line; removed in our copy)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code; only curl commands named in the instructions. |
| D. Dependencies | N/A | None installed. |
| E. Network | Pass | `registry.npmjs.org` (npm metadata), `api.npmjs.org` (npm download counts), `pypi.org` (PyPI metadata), `pypistats.org` (PyPI download stats) - all HTTPS, read-only, keyless, no telemetry; only the package name is sent. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Class C - no bundled code to run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: ["curl"]` - filesystem read `none`, write `none` - network `[api.npmjs.org, pypi.org, pypistats.org, registry.npmjs.org]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/devops` (also: `engineering/backend`)

## Findings disposition and modifications

Modified - see `skills/package-health/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line; Replaced dangling links outside this skill folder with plain text: github-repo-vitals. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Registry reads only. The skill instructs the agent to run keyless curl calls against npm and PyPI public APIs when the user asks for a package check; no credentials, no user data, no writes.
