# Review Checklist — `huggingface-hf-share-trace`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** MCP/PTC instructions for sharing agent traces privately on HF Hub; needs LICENSE and explicit declaration/confirmation for reading local session logs.
- **Fixes applied:** missing LICENSE file in folder; declare read access to local agent session directories (~/.claude/projects, ~/.codex/sessions, ~/.pi/agent/sessions, ~/.factory/sessions) and require explicit user confirmation before uploading (see `skills/huggingface-hf-share-trace/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 3 soft note(s), `content_sha256: 4cba083b7de51d607ed06ae263f2ab97580d9d5c7019c43229ea6f2b29751f20`.
