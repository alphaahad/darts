# Review Checklist — `huggingface-vision-trainer`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Class C vision training scripts and references; needs LICENSE, pinned PEP 723 dependencies, and capability declarations.
- **Fixes applied:**
  - missing LICENSE file in folder
  - pin PEP 723 dependencies in scripts/*.py to exact versions (R11)
  - declare network domains (huggingface.co, datasets-server.huggingface.co, pypi.org) and HF_TOKEN env usage, plus confirm paid HF Jobs runs
- **Scanner:** `hard_failures: 0`, `findings: 5` (soft notes only)
