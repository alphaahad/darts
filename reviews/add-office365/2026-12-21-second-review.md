# Second review: `add-office365`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 157 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 72 | yes |

- Risk class: C (agree with `source.json`; runs the Power Platform CLI which may create a cloud connection with the user's Microsoft account, and edits project files)
- Verdict: REQUEST CHANGES
- Blockers:
  1. `capabilities.executes_code` is `false`, but the skill instructs the agent to run `pa app add data-source --connector office365 --non-interactive`, `pa connection create`, and `npm run build` via Bash (`allowed-tools` includes `Bash`). Declare the executed CLIs/interpreters.
  2. Steps 1, 2 and 6 rely on `shared-instructions.md` and `connector-reference.md` for the memory-bank procedure, connection creation and outcome table, but those files are not in the skill folder (the links were only turned into plain text). As written the skill cannot be followed reliably; include the referenced files or inline the needed instructions.
  3. Step 2 says to tell the user that adding Office 365 Outlook may create a connection with their account, then immediately runs the command without waiting for explicit user confirmation (`--non-interactive`). Creating an account-linked connection is an outward-facing remote state change and should require explicit confirmation first (checklist B).
- Notes:
  - Provenance: MIT, pinned commit `e1c512b27131796598777f50a5c66b3407ac1093`, author Microsoft; `LICENSE` matches. Top modification notice and `CHANGES.md` present.
  - The `SendEmailV2`, `CalendarDeleteItem` etc. snippets are code examples for the user's own Power Apps project, not actions the skill executes itself; "Do NOT deploy yet" is appropriate. Not R21 by itself.
  - No hidden content, injection or reviewer text (re-scan: 0 hits). Declared network `api.powerplatform.com` / `login.microsoftonline.com` matches the CLI workflow; `credentials: []` omits the user's Power Platform CLI login session (schema note).
