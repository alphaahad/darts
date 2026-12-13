# Review Checklist — `huggingface-hf-sandbox`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Clean Class A MCP/PTC instructions for HF Sandboxes with GPU cost confirmation; needs LICENSE file and pinned example deps.
- **Fixes applied:** missing LICENSE file in folder; pin `pip install -q polars==<version>` and avoid `:latest` image tag in SKILL.md examples (see `skills/huggingface-hf-sandbox/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 1 soft note(s), `content_sha256: b3a6c2095710549d742db7f3f82951543420e02f9040a7cead088237b581efcd`.
