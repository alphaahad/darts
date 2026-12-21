# Review checklist: `comet-classic-039-build`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/rpamis/comet @ `65756a0a0a6342585e879cc0eff5da4e9bcc803a` (path `eval/local/skills/benchmarks/039-release/comet-classic-039-build`)
- **Content SHA-256:** `3b48ed152f9771fdc880d3ed8771daf4d7942e17e620fc5dab0c85a6d3631f45`
- **Risk class:** B
- **Verdict:** **Dropped** - not standalone (benchmark fixture)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 304 lines | yes |

## Findings disposition

MIT licence is fine, but the folder is a frozen benchmark fixture (`eval/local/skills/benchmarks/039-release/`) of one phase of the Comet workflow (frontmatter name `comet-build`). Its first step searches the current directory, `$HOME/.*/skills`, `~/.config` and `~/.gemini` for a `comet-env.sh` script and sources it, then drives `comet-state`/`comet-guard` scripts and the Superpowers skills - none of which are in this folder. Standalone it cannot run, and sourcing a script found by searching home directories is code outside the reviewed payload (R11). If wanted, the complete Comet skill should be reviewed from its main path. No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
