# Review checklist: `amazon-memo`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/magnus919/agent-skills @ `c58f6cd69fef7a7544fa1eb6f1af74b36c29dad6` (path `amazon-memo`)
- **Content SHA-256:** `f2ff1f70d9879ad13853ff83995011c81c0775c042236aa897731e5d628f6596`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `evals/evals.json` | 125 lines | yes |
| `LICENSE.md` | 21 lines | yes |
| `README.md` | 43 lines | yes |
| `references/forms-and-length.md` | 81 lines | yes |
| `references/readability-review.md` | 63 lines | yes |
| `references/review-practices.md` | 40 lines | yes |
| `references/sources.md` | 55 lines | yes |
| `references/synthetic-examples.md` | 74 lines | yes |
| `SKILL.md` | 112 lines | yes |
| `templates/decision-narrative.md` | 38 lines | yes |
| `templates/pr-faq.md` | 41 lines | yes |
| `templates/short-brief.md` | 20 lines | yes |

## Findings disposition

No scanner findings. Instructions, three templates, five reference files, a README and an evals file (JSON test cases, not code). Links in `references/sources.md` are citations for the human; nothing is fetched by code. The skill forbids fabricating evidence, testimonials or page counts and states it does not send, publish or schedule anything. Names Amazon only descriptively and labels all scaffolds as original, not official Amazon templates. Licence file is `LICENSE.md` (MIT).

## Capabilities

Instructions only - reads the user's notes and drafts in the working folder and writes memo drafts there; no code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
