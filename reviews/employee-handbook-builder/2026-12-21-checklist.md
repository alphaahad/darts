# Review checklist: `employee-handbook-builder`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `employee-handbook-builder`)
- **Content SHA-256:** `36c8aa9392ccb4ca4083919e2a6579b860915a20aa7b49c23d7ab932127dd7ab`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 34 lines | yes |

## Findings disposition

No scanner findings. Employment-law adjacent (R23): the skill is explicitly "drafting support, not legal advice", requires the attorney-review framing inside the deliverable itself, never presents the draft as legally sufficient, and marks every jurisdiction-dependent rule as `[STATE CHECK: ...]` to verify with counsel or the state labour department - this satisfies the professional-consultation requirement. WebSearch is the agent's own tool; no domain is named. No commands, credentials or hidden content.

## Capabilities

Instructions only - reads any existing handbook in the working folder and writes the new handbook files there; no code, no network domain of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
