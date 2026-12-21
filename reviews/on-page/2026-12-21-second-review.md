# Second review: `on-page`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 70 | yes |
| `LICENSE.md` | 21 | yes |
| `source.json` | 71 | yes |

- Risk class: C (agree with `source.json`; edits project files in the working folder and can call an optional `linkdr.com` GSC MCP under the user's account)
- Verdict: REQUEST CHANGES
- Blockers:
  1. Capability declaration understates what the skill tells the agent to execute/contact: `SKILL.md` includes an agent-run command `curl -s <url> | rg '<target-path>'` (line 28) and `bun run check` (line 53), yet `executes_code` is `false`. `network` lists only `linkdr.com` even though live HTML is fetched by curl from the target URL. Declare the executed commands/interpreters (`curl`, shell/bun) and clarify the user-supplied target-site fetch scope.
- Notes:
  - Provenance: MIT, pinned commit `2a9cbc690e88c286841500484602b854fc593de1`, author Ilias Ism; `LICENSE.md` matches. `modified: false` with no `CHANGES.md`/notice is consistent.
  - No injection, hidden content, reviewer-directed text or fetch-and-obey instruction (re-scan: 0 hits).
  - Workflow explicitly edits the user's route/component/MDX files to "ship the real fix", which is the requested task and matches `filesystem.write: working-folder`; no deploys, pushes or messages.
  - LinkDR GSC MCP mention is conditional ("when connected") and read-only; author/product tie noted, but it is not unasked promotional insertion into the output (R24 clean). Sibling skill names (`seo-title-optimization`, `intro`, `google-search-console`) are plain-text cross-references to skills outside this folder (functional note).
