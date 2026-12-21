# Review Checklist — `huggingface-datasets`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Dataset Viewer API and Hub upload guide; needs LICENSE, pinned npx package, and confirmation gate for reading local agent session folders.
- **Fixes applied:** missing LICENSE file in folder; pin `npx -y @huggingface/hub@<version>` (R11); require explicit user confirmation before reading/uploading ~/.claude/projects, ~/.codex/sessions, or ~/.pi/agent/sessions (see `skills/huggingface-datasets/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 5 soft note(s), `content_sha256: b44b36eda770fecd5fcb8dd77cf817534d32df98b02f41b52d4229e2803612b0`.

## Re-grade, 2026-12-21

Re-graded to **Class C** under the 2026-12-21 rule (the agent changes remote state, publishes, or acts with the user's login/credentials through its own tools). Set to `awaiting-sign-off`: Class C needs a sandbox report with network monitoring and a second review before approval.
