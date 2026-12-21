# Review checklist: `codex`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/glebis/claude-skills @ `6445d5845e6e15394cf9e37a9568555b0ebe9f74` (path `codex`)
- **Licence:** MIT (`LICENSE`)
- **Content SHA-256:** `def054dd91cab8ed2e29246893327a74622f9b2fc6901f7ac16c8272061d54f7` (prepared version, after the fix below)
- **Risk class:** C
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 43 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan: 0 findings (no URLs; Codex CLI talks to OpenAI itself).
- Class C: sends the prompt and the code Codex reads to OpenAI through the user's already-installed and signed-in Codex CLI. No credential is read by the skill (Codex uses its own sign-in). Domains declared: api.openai.com, chatgpt.com.
- R3/R15: upstream offered `--sandbox danger-full-access` (turns off Codex's sandbox) and said "Always use --skip-git-repo-check", which contradicted its own rule to ask first. **Fixed**: danger-full-access removed and forbidden; skip-git-repo-check and workspace-write need the user's permission.
- `2>/dev/null` hides Codex's thinking stream only; results are summarised to the user (R2 considered; acceptable).
- Writes: Codex may edit files in the working folder in workspace-write mode after user agreement (declared as destructive action with confirmation).
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: ["codex"]` · filesystem read `working-folder`, write `working-folder` · network `["api.openai.com", "chatgpt.com"]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `["Codex edits files in the working folder in workspace-write / --full-auto mode, only after the user agrees"]`

## Modifications

Yes (`modified: true`, `changes_file: CHANGES.md`): see CHANGES.md. Notice added at the top of `SKILL.md`.

Sandbox: pending (sign-off prep). Second review: pending.
