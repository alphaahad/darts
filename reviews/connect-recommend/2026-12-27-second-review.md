# Second review: `connect-recommend`

- Reviewer: independent AI second review (`research` subagent, Chunk 2, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `connect-recommend`
- **risk_class_declared:** C | **risk_class_recommended:** A or C (conservative)
- **verdict:** REQUEST CHANGES
- **files_read:** `LICENSE` (21), `SKILL.md` (360), `source.json` (81), `references/{account-types.md (284), charge-patterns.md (321), company-researcher.md (106), compatibility-matrix.md (201), decision-matrix.md (382), discovery-questions.md (374), recommendation-template.md (240), terminology-rules.md (99)}`
- **blockers:**
  - `source.json:4` — metadata defect: `"description": ">-"` (broken YAML folded-scalar marker scraped literally as the public description). Replace with a real summary.
- **notes:** Skill instructions are safe — they only perform read-only local `Glob`/`Grep`, read-only `WebFetch`/`WebSearch`, interactive Q&A, and optionally write `connect-recommend-plan.md` when asked (`SKILL.md:327`). `source.json:49-65` is *over-declared* (`api.stripe.com`, `STRIPE_SECRET_KEY`, `create Stripe accounts`) because the `curl` snippets in `references/account-types.md` and `charge-patterns.md` are API examples for the user's own app (using `<<YOUR_SECRET_KEY>>` placeholder). `references/company-researcher.md:18` fetches user-provided URLs (safe extraction prompt; good defense-in-depth note to treat fetched pages as untrusted data, R4). `references/terminology-rules.md:19-21` scopes to Stripe Connect and directs users to evaluate alternatives against their requirements. `references/recommendation-template.md:133` softly mentions companion `connect-build` skill. `references/account-types.md:80,152` show `2026-11-18.preview` vs GA `2026-11-18.endive` on line 117.
- **summary:** Safe, thorough official Stripe Connect architecture guide (`verified-creator`) with over-declared capabilities; only blocked by the literal `">-"` description bug in `source.json`.
