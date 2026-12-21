# Review checklist: `library-skills`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/tiangolo/library-skills @ `a7214585f0cf3e933d2d15181d6c4bf35f25d51f` (path `ts/src/tool_skill`)
- **Content SHA-256:** `d8c2e88aab62a3489d310334c9a2617d1a521e5abd0445ddff0f4c3d6a9bcd7b (prepared folder, recomputed after the edit; the intake scan hash was dafa7169e724aef11c4100298d96fb5423d9ab98958cc4fa3016e0cc672988a5)`
- **Licence:** MIT (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1086 | yes |
| `SKILL.md` | 2905 | yes |
| `CHANGES.md` | 678 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: 2 soft findings (R11, shell-pattern) on `SKILL.md` lines 18 and 39: `uv sync` / `npm install` / `bun install` - these install the user's own project dependencies from its lockfile as normal project setup, not packages introduced by the skill. The npx finding from intake is gone after the edit.
- Domains found: `library-skills.io` (the tool's documentation site, linked in the text) and `github.com` (the original link in the change notice).
- Prepared-folder re-scan: 0 hard failure(s); the remaining findings are the two project-setup lines explained above.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use by the skill itself; the CLI talks to the package registries when the user installs a version, which is why the text now requires the user's agreement first. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/devops` (also: `engineering/fullstack`)

## Findings disposition and modifications

Modified (MIT allows it): the floating `uvx`/`npx` launcher was replaced with an installed-copy-only invocation and an ask-first rule before any install - SAFETY.md R11. See `CHANGES.md`; the file carries a top notice.

## Notes

The skill manages agent-skill symlinks inside the user's project folder through the library-skills CLI; it only removes managed symlinks and tells the agent not to delete hand-authored skill directories.
