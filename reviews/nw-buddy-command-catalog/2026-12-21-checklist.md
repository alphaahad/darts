# Review checklist: `nw-buddy-command-catalog`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nwave-ai/nwave @ `1b94bacdc998051679bfb1b26d44f5298be0b7cf` (path `nWave/skills/nw-buddy-command-catalog`)
- **Content SHA-256:** `0835e1850fe522b315fa2f7c294da8753a81e8793dc8d3853f7c3b4a59897e33`
- **Risk class:** A
- **Verdict:** **Dropped** - not standalone (inert framework fragment)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 64 lines | yes |

## Findings disposition

MIT licence is fine, but the skill is marked both `user-invocable: false` and `disable-model-invocation: true`, so it can never be triggered on its own; it is an internal command table for nWave's `nwdes`/`nwave-ai` CLIs and points to the `nw-nwdes` skill for the authoritative route. Outside an nWave install it does nothing. No safety problem found. No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
