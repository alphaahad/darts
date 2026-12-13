# Review Checklist — `hf-cloud-aws-context-discovery`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Official read-only AWS CLI context discovery guide; needs LICENSE file and explicit declaration of ~/.aws/ config read scope.
- **Fixes applied:** missing LICENSE file in folder; declare read-only access to ~/.aws/config and ~/.aws/credentials when aws CLI fallback is used (see `skills/hf-cloud-aws-context-discovery/CHANGES.md`).
- **Scanner result:** `hard_failures: 0`, 3 soft note(s), `content_sha256: a8c26bdd9872cf565e03ab23768dff71fffe3fd10cc855638a8c58d79d7d914a`.
