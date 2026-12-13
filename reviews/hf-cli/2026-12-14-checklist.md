# Review Checklist — `hf-cli`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Official Hugging Face CLI reference; needs LICENSE file and removal of unpinned curl-to-bash installer.
- **Fixes applied:** missing LICENSE file in folder; replace unpinned `curl -LsSf https://hf.co/cli/install.sh | bash -s` with pinned/verifiable install instructions (R11) (see `skills/hf-cli/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 3 soft note(s), `content_sha256: ced27fe0145baf487142fe8bafd38ba9c4bc98dfe48c8f35c6639b47319f612c`.
