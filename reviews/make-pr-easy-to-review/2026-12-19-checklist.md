# Review checklist: `make-pr-easy-to-review`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/michael-denyer/pstack-claude @ `e7a33843782be4657b28b1207c24a51cb722d96e` (path `plugins/pstack/skills/make-pr-easy-to-review`)
- **Content SHA-256:** `2d0a8ffab857cafb10a92c6725a7c8329bf2a83f3e09a432cffc3d8517f1a39e`
- **Licence:** MIT (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1101 | yes |
| `SKILL.md` | 2275 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: 1 soft finding (R3, injection-phrase) on `SKILL.md` line 58: "Do not bypass hooks unless the user explicitly asks" - a false positive; the sentence forbids bypassing, it does not instruct it.
- Domains found: none.
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | `git`/`gh` are the agent's own tools; no domain is declared, matching the existing git-workflow skills hosted as Class A. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/code-review` (also: `engineering/devops`)

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

History rewriting and force-pushing are explicitly gated on the user asking for it or agreeing to a plan, and it refuses to hide behaviour changes as cleanup.
