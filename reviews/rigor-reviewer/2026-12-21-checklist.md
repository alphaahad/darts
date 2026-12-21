# Review checklist: `rigor-reviewer`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/orchestra-research/ai-research-skills @ `773a52944ba4747a18bd4ae9ade53fff041adcbc` (path `22-agent-native-research-artifact/rigor-reviewer`)
- **Content SHA-256:** `4f29dc9f0af6b7c1aeaad3db938da5ca60b13517ecb3a844955a7bb0c097d4c3`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `references/review-dimensions.md` | 181 lines | yes |
| `SKILL.md` | 322 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

No scanner findings. Instructions only: reads the ARA directory with native tools and writes one `level2_report.json` at the artifact root. It explicitly forbids executing code, fetching URLs or consulting outside sources. The opening "You are an objective research reviewer" is a role prompt for the task, not text addressed to Darts reviewers (R5 not engaged). Frontmatter name is `ara-rigor-reviewer`; the Darts id follows the upstream folder name.

## Capabilities

Instructions only - reads the artifact folder and writes `level2_report.json` into it; no bundled code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
