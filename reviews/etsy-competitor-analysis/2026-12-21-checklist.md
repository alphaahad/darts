# Review checklist: `etsy-competitor-analysis`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nexscope-ai/ecommerce-skills @ `55c38c0fcc487d68041199cbd6a6c70fdd3d1f8a` (path `etsy-competitor-analysis`)
- **Content SHA-256:** `e41c15a8f4bb86a63db2405e6c4b0631a76e8f6701d6ed33303a1c4bf9959edc`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 56 lines | yes |

## Automated scan

Scanner: 0 hard failures, 1 soft hits.
- `R11` shell-pattern at `SKILL.md:27`: npx runs a package from the registry: npx skills add nexscope-ai/eCommerce-Skills --skill etsy-competitor-analysis -g

## Findings disposition

R11 soft hit at `SKILL.md:27`: an `npx skills add nexscope-ai/eCommerce-Skills ...` install line in an 'Install' section addressed to the human; the agent is not told to run it and Darts users install from the hosted copy, so no action (same as approved siblings `market-gap-analysis`, `google-shopping-optimization`). The two `nexscope.ai/?co-from=skill` links sit in the skill's own Limitations line and author footer; they are not instructions to insert promotion into the user's output (R24 not engaged), kept as in the siblings. The skill is thin - a capability list and output shape with no detailed method - so its value comes mostly from the model's general knowledge; the description says so ('general guidance').

## Capabilities

Instructions only - works from shop details the user supplies; no bundled code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
