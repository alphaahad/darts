# Review Checklist — `huggingface-hf-space-artifact`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** MCP/PTC instructions for publishing Spaces; needs LICENSE, resolution of missing reference files, and pinned CDN import.
- **Fixes applied:** missing LICENSE file in folder; bundle or remove broken references to missing `references/readme-frontmatter.md` and `references/zerogpu.md`; pin CDN import `@huggingface/transformers` version in example (see `skills/huggingface-hf-space-artifact/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 0 soft note(s), `content_sha256: e55031bedc8f10845c120ed4803cc8c51f6de5ae028ed74aad1ff28c91f8bdec`.
