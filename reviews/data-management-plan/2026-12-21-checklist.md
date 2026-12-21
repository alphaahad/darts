# Review checklist: `data-management-plan`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/pedrohcgs/claude-code-my-workflow @ `fe7077463c06e6d1572bb6c13d1b00525a4ff28e` (path `.claude/skills/data-management-plan`)
- **Content SHA-256:** `4472782cc3e4db6783a4a7b576b834acc0e256e986d200464bc7d65c7ac16f79`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 125 lines | yes |

## Findings disposition

No scanner findings. User-invoked document generator (`disable-model-invocation: true`); it writes a draft to `quality_reports/dmp/` and submits nothing. It references sibling rules and skills from the author's workflow (`.claude/rules/confidential-data.md`, `/capture-environment`, `/replication-package`, `/verify-claims`, ...) that are not in this folder; without them it still drafts from the funder schemas and general practice, and its [CLARIFY:] convention prevents invented facts. No commands, network, credentials or hidden content.

## Capabilities

Instructions only - reads the research spec or grant draft in the working folder and writes the DMP draft and checklist there; no code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
