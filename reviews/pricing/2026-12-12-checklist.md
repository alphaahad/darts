# Review record: pricing

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: Read all 9 files. The upstream diff matches CHANGES.md exactly (one line plus the notice); LICENSE is verbatim from the repo root; the scanner is clean. The only domains are sawtoothsoftware.com, which is a cited source the user asked about and not promotion, and github.com.
Blockers: none
Proposed changes:
1. `source.json` `description`: it is cut off mid-word at 300 characters ("…For offers on services, cou") and points to `paywalls`/`offers` skills that are not in the collection. Replace it with: "Helps set SaaS pricing and packaging: value metrics, tiers, freemium and trials, willingness-to-pay research, price increases and pricing-page teardowns."
2. `references/pricing-models.md`, "The Low-Price Retention Counterpoint": "Josh Pigford of SpyFu" should become "Josh Pigford of Baremetrics". Pigford founded Baremetrics; SpyFu is not his company. This is a wrong attribution.
3. `references/pricing-models.md`, the same section: "customers who negotiate for a discount tend to churn at roughly **2x** the rate" should become "customers who negotiate for a discount are often reported to churn faster (an operator rule of thumb, not a sourced figure)". Same treatment in `references/tier-structure.md`, where "(40-50% vs. 15-25%)" should become "(often reported as markedly higher; figures vary widely)". These statistics are unsourced.
4. `SKILL.md` line 99: "When early Intercom agonized over pricing, Jason Fried's advice was essentially: just charge $50…" should become "A widely retold piece of founder advice: just charge $50 and see what happens." I could not verify the attribution; keep it only if someone can source it.
Decide: Should agent web fetches (here, the pricing-page teardown) be declared in `capabilities.network`, or is `[]` correct because the skill ships no code? This applies to G3.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
