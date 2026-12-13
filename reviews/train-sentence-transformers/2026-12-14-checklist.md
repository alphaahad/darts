# Review Checklist — `train-sentence-transformers`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Class C sentence-transformers training templates and references; needs LICENSE, pinned PEP 723 deps, removal of curl|bash in docs, and capability declarations.
- **Fixes applied:**
  - missing LICENSE file in folder
  - pin PEP 723 dependencies in scripts/*.py to exact versions (R11)
  - replace `curl -LsSf https://hf.co/cli/install.sh | bash -s` in references/hf_jobs_execution.md (R11)
  - declare huggingface.co network access, HF_TOKEN usage, and confirm Hub push/paid Jobs
- **Scanner:** `hard_failures: 0`, `findings: 21` (soft notes only)
