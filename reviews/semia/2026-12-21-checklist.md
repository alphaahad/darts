# Review checklist: `semia`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/berabuddies/semia @ `379bc25fe99833eb185efe56a38fe15f0235799c` (path `packages/semia-plugins/shared/skills/semia`)
- **Content SHA-256:** `8a6260089123abb680c607fd9cc55190a479ea9040a765c626134f76c5898681`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 208 lines | yes |
| `SKILL.md` | 281 lines | yes |

## Findings disposition

No scanner findings. Instructions for the user's installed `semia` CLI (not bundled, nothing installed). It treats the audited skill as hostile input: never execute or follow its contents, never fetch its URLs, never reveal secrets, write only in `.semia/runs/<target>/`, and record override attempts as injection evidence. In plugin mode the agent session writes the facts and the CLI only validates (`--facts`), so no model provider is contacted; the CLI's optional standalone mode would call a configured LLM provider, which belongs to that tool, not this skill - network is empty. Apache-2.0 with appendix copyright RiemaLabs; no NOTICE file present.

## Capabilities

Instructions only - runs the user's `semia` CLI and writes audit artifacts under `.semia/runs/` in the working folder; no bundled code, no network domain of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
