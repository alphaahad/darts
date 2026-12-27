# Second review: `collab-proof`

- Reviewer: independent AI second review (`research` subagent, Chunk 2, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `collab-proof`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** REQUEST CHANGES
- **files_read:** `LICENSE` (21), `SKILL.md` (392), `source.json` (74), `references/{ai-collaboration-evidence.md (38), developer-portfolio-proof.md (68), session-documentation-patterns.md (66), tamper-evident-proof.md (71)}`
- **blockers:**
  - `SKILL.md:16,207-245,323` & `source.json:45` — SAFETY.md §5: `source.json` declares `executes_code: false`, but `SKILL.md` explicitly runs `git`, inline `python3 -c`, and `bash` heredocs. Update `executes_code` (e.g. `["bash", "python3"]` or `["bash", "python3", "git"]`).
  - `SKILL.md:212-213` & `source.json:47` — R18 / §5 / T6-T7 privacy: `source.json` declares `filesystem.read: "working-folder"`, but the inline Python reads **`~/.claude/projects/**/*.jsonl`** (most recently modified transcript across *all* projects — could pull prompts containing secrets from an unrelated project into the generated HTML proof!). Either remove/opt-in gate it with user consent and scope to current project, or declare the path explicitly (note reading outside working folder requires justification).
  - `references/tamper-evident-proof.md:20` — R16 / R21: shows `git push origin refs/notes/collab-proof` without explicit user-confirmation wording in `SKILL.md` or the reference file (even though `source.json:57` says `"(after user confirms)"`).
- **notes:** `SKILL.md:217` opens transcript JSONL without `encoding="utf-8"` (may fail on Windows with non-ASCII prompts). `SKILL.md:329` uses macOS-only `open` command. `references/session-documentation-patterns.md:56-61` shows a `SessionEnd` hook example (informational only; does not instruct installing it). `SKILL.md:364-383` writes/deletes `session-history/.tmp-*.json` inside working-folder.
- **summary:** Interesting session-attribution workflow, but undeclared `python3`/`bash` execution, cross-project reading of `~/.claude/projects/**/*.jsonl`, and missing explicit `git push` confirmation wording must be fixed.
