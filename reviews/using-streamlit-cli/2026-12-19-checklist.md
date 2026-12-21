# Review checklist: `using-streamlit-cli`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/iusztinpaul/designing-real-world-ai-agents-workshop @ `ea4f6e949f66a3535e54ed02f345e2ec64b2176e` (path `.agents/skills/developing-with-streamlit/skills/using-streamlit-cli`)
- **Content SHA-256:** `952756d51a4a3a4e5e0ce4e2b065a454a6ebdde13bc9d68acc0a335fd2c48aa5 (prepared folder, recomputed after the edit; the intake scan hash was 0eb10e9cb7552d143a513ea94e855fac81179865be1a989042ec9e82c8df2163)`
- **Licence:** MIT (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1085 | yes |
| `SKILL.md` | 4512 | yes |
| `CHANGES.md` | 634 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none after the edit.
- Domains found: `docs.streamlit.io` (reference documentation links) and `github.com` (the original link in the change notice).
- Prepared-folder re-scan: 0 hard failure(s), 0 soft findings.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | The remaining domains are documentation links, not contacted by the skill. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/fullstack` (also: `data/bi`)

## Findings disposition and modifications

Modified (MIT allows it): removed the `URL` entrypoint row and the example that ran a remote script from a URL - SAFETY.md R11. See `CHANGES.md`; the file carries a top notice.

## Notes

CLI reference for Streamlit. `uv run streamlit run` uses the project's own locked environment; no packages are introduced by the skill.
