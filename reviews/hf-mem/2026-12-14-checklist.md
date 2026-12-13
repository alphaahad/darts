# Review Checklist — `hf-mem`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Concise VRAM estimation instructions via uvx hf-mem; needs LICENSE file, license alignment, and pinned uvx version.
- **Fixes applied:** missing LICENSE file in folder; resolve license mismatch (SKILL.md frontmatter says `mit` while repo root is `Apache-2.0`); pin `uvx hf-mem==<version>` in command example (R11) (see `skills/hf-mem/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 0 soft note(s), `content_sha256: 7c3e5bc72aec4bcec6eb6e036951cb7739d192730b36cbdfd7786377a5b05b17`.
