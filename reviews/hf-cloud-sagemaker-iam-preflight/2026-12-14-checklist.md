# Review Checklist — `hf-cloud-sagemaker-iam-preflight`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Bundled Python scripts call AWS IAM/STS APIs via aws CLI (Class C, not B); needs capability declaration, confirmation gate, and LICENSE.
- **Fixes applied:** missing LICENSE file in folder; declare AWS IAM/STS network access for check_role.py and create_role.py; require explicit user confirmation before create_role.py creates IAM roles (see `skills/hf-cloud-sagemaker-iam-preflight/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 0 soft note(s), `content_sha256: 3f496db0794646930085ebcaf1ae9fa19f2b2dd559312ae566ea8063a52d8ccf`.
