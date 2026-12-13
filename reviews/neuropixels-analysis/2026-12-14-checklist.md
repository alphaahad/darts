# Review Checklist — `neuropixels-analysis`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 6)
- **Summary:** SpikeInterface electrophysiology pipeline with optional HuggingFace/Anthropic calls; needs R24 removal and R11 package pinning.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 449-464).
  - Pin all packages in SKILL.md:395-409 (numpy, scipy, pandas, matplotlib, numba, scikit-learn, kilosort, mountainsort5, huggingface_hub, skops, anthropic, ibl-neuropixel, ibllib, bombcell) (R11).
