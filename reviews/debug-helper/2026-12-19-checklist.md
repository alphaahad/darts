# Review checklist: `debug-helper`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/inbharatai/claude-skills @ `02077f8b2c05946a71fa087dee6d614c0b4e4e0d` (path `skills/debug-helper`)
- **Content SHA-256:** `ea0aa817ac14c680a3078836d283e9e32951042c9d5636fbf95090c0473da465`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 67 lines | yes |

## Findings disposition

No scanner findings. Instructions only: generic debugging advice (error analysis, stack traces, fix suggestions); no commands, no network, no credentials, no hidden content. The frontmatter credits “Claude Code” but the folder LICENSE (MIT, InBharat AI) governs the credit; the author is recorded as the upstream owner InBharat.ai.

## Capabilities

Instructions only - reads the user's error text and code in the working folder; no bundled code, no network domain of its own, no credentials, no installs, no persistent changes, no destructive actions.

## Modifications

None - copied verbatim.
