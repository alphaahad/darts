# Review checklist: `nw-distill`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nwave-ai/nwave @ `1b94bacdc998051679bfb1b26d44f5298be0b7cf` (path `nWave/skills/nw-distill`)
- **Content SHA-256:** `d43b526991bdb24bbb8be2beb9970f343f6bd8d2e0a1f62557db243b35801275`
- **Risk class:** A
- **Verdict:** **Dropped** - not standalone (framework role prompt)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 101 lines | yes |

## Findings disposition

MIT licence is fine, but the content is an internal role prompt of the nWave delivery framework: it operates on nwdes handoff records, `.nwave/examine.json`, and roughly ten sibling `nw-*` skills (`nw-nwdes`, `nw-review`, `nw-test-design-mandates`, `nw-cross-cutting-invariants`, ...) and reads `~/.claude/skills/nw-at-completeness-check/SKILL.md`, none of which are in this folder. It is not usable on its own and its framework-specific vocabulary would mislead a general user. No safety problem found. No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
