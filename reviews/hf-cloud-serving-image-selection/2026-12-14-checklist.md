# Review Checklist — `hf-cloud-serving-image-selection`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Class C DLC image selection guide and ECR mirroring script; needs capability declaration for contacted registries/domains and LICENSE.
- **Fixes applied:** missing LICENSE file in folder; declare network domains (amazonaws.com, public.ecr.aws, ghcr.io, aws.github.io, api.github.com, raw.githubusercontent.com, huggingface.co) for mirror_image.py and catalog lookups (see `skills/hf-cloud-serving-image-selection/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 0 soft note(s), `content_sha256: a4798f02698abfbba2ef75919024ff3d0c41ac539b8a05166844978c8a32770e`.
