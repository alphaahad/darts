# Second review: `scribiz`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 111 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE.md` | 21 | yes |
| `source.json` | 78 | yes |

- Risk class: C (agree with `source.json`; external MCP server/CLI with user media and account data)
- Verdict: REQUEST CHANGES
- Blockers:
  1. `SKILL.md` line 109 tells the agent that Instagram usually needs `--cookies-from-browser chrome`. That would make the CLI read the user's browser cookie store, an undeclared credential/browser-data source (`credentials` lists only `SCRIBIZ_API_KEY`). Violates R13 / checklist F. Remove it or explicitly forbid the agent from using browser-cookie flags.
  2. Capability declaration is narrower than the skill's documented behaviour: the CLI is described for YouTube, TikTok, Instagram, X, Vimeo, podcast feeds and direct links, and `scribiz setup` supports the user's own Gemini API key, yet `network` lists only `scribiz.com` and `www.youtube.com` and `credentials` only `SCRIBIZ_API_KEY`. `scribiz login` also stores a session credential/persistent state. Narrow the instructions or reconcile the declaration.
- Notes:
  - Provenance: MIT, pinned commit `2a9cbc690e88c286841500484602b854fc593de1`, author Ilias Ism; `LICENSE.md` matches. Modification notice at top and `CHANGES.md` accurately record the user-run setup clarification.
  - The added line ("one-time setup steps for the user... Never edit the agent's own configuration files or install packages on your own") mitigates the scanner R14 hits at `~/.codex/config.toml` / `mcp_servers.scribiz` and the R11 hits at `npm install -g scribiz` / `npx scribiz`. The unpinned install/`npx` commands are still present as user setup; pin a reviewed version or state clearly that the agent must never run them.
  - No hidden content or reviewer-directed text. External docs links are informational, not fetch-and-obey instructions. Not an R24 output-promotion issue (the skill's purpose is using the Scribiz tool).
