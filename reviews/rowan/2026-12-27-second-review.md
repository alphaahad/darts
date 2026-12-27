# Second review: `rowan`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `rowan`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `source.json` (80), `LICENSE.md` (21), `SKILL.md` (433), `references/access_and_pricing.md` (31), `references/batch_and_webhooks.md` (181), `references/end_to_end_example.md` (115), `references/troubleshooting.md` (150), `references/workflow_catalog.md` (335). (No bundled code files.)
- **blockers:** none
- **notes:**
  - **CREDITS.md** discrepancy: `SKILL.md:4` frontmatter says `license: Proprietary (API key required)` and `SKILL.md:10` says `skill-author: Rowan Science`, whereas `LICENSE.md` and `source.json:31-39` state `MIT` and `K-Dense` (`Copyright (c) 2025 K-Dense Inc.`).
  - `SKILL.md:47,74` runs `uv pip install "rowan-python==3.2.0"` (exact pin — good!), while `source.json:50-52` lists only `executes_code: ["python"]`; consider adding `"uv"`.
  - Paid compute credits (`$0.04/credit`): `SKILL.md:64` and `access_and_pricing.md:27-31` warn about credits and recommend `max_credits`/pilots; adding an explicit "confirm with the user before submitting paid/batch jobs" instruction would strengthen `R21`/T14 protection.
  - `references/batch_and_webhooks.md:125` reads `ROWAN_WEBHOOK_SECRET` inside an illustrative FastAPI receiver example for the user's own app (does not count as a skill credential under `SAFETY.md` §4).
  - No `R24` citation block present.
- **summary:** Thorough, accurate, HTTPS-only cloud chemistry skill with pinned `rowan-python==3.2.0` and single declared credential (`ROWAN_API_KEY`). Reconcile the `SKILL.md` frontmatter licence/author metadata and consider noting `uv` and explicit credit-spend confirmation.
