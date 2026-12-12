# Proposed changes: group-08
Reviewer: AI second review (independent of the preparer), 2026-12-12. Nothing below has been applied.

## Summary table
| id | class | verdict | blockers | changes proposed |
|---|---|---|---|---|
| pricing | A | APPROVE WITH CHANGES | none | 4 (truncated record description; wrong attribution; unsourced stats) |
| prior-authorization-letter | A | APPROVE AS IS | none | 0 |
| privacy-notice-eu | A | APPROVE WITH CHANGES | none | 6 (small legal-accuracy and consistency fixes) |
| process-doc | A | APPROVE AS IS | none | 0 |
| punch-list-builder | A | APPROVE AS IS | none | 0 |
| reconciliation | A | APPROVE AS IS | none | 0 |
| restaurant-line-cook-service | A | APPROVE WITH CHANGES | none | 1 (ground-meat hold time) |
| restaurant-menu | A | APPROVE WITH CHANGES | none | 4 (rubric invites invented stories; matrix rule; "zero cost" claim) |
| restaurant-table-manager | A | APPROVE AS IS | none | 0 |
| resume | A | APPROVE WITH CHANGES | none | 1 (one leftover "the skill quantifies them") |
| review-contract | A | APPROVE AS IS | none | 0 (1 optional) |
| room-refresh-brief | A | APPROVE AS IS | none | 0 (record fields needed at approval) |

No blockers and no rejections. All 12 are Class A, so no sandbox runs apply.

**Group-wide findings (records, not skill content):**
- G1. Every `source.json` here sets `review.checklist` to a file that does not exist (`reviews/<id>/2026-12-12-checklist.md`; `reviews/room-refresh-brief/first-pass-checklist.md`). `build_site.py` turns it into a "Read the review checklist" link, so all 12 pages would link to nothing. Before approval, either commit the checklists or set the field to `null`.
- G2. `content_sha256` is the upstream hash. For all 11 third-party skills I recomputed it with `scripts/scan_skill.py` over the upstream skill folder at the pinned commit, and it matches exactly. For room-refresh-brief it is the hash of the folder without `source.json`. The hashes of the prepared folders differ, as expected. Noted only, not fixed.
- G3. Some skills use the agent's own web or connector tools while declaring `network: []`. pricing's teardown fetches a pricing URL. restaurant-menu uses WebSearch, but only when the user asks. review-contract accepts a CLM or cloud URL. process-doc uses wiki and tracker connectors, and its outward actions are declared under `destructive_actions`. The skills themselves contact nothing. Decide one policy for declaring agent-tool use (see Decide under pricing).

## pricing
Verdict: APPROVE WITH CHANGES
Checked: Read all 9 files. The upstream diff matches CHANGES.md exactly (one line plus the notice); LICENSE is verbatim from the repo root; the scanner is clean. The only domains are sawtoothsoftware.com, which is a cited source the user asked about and not promotion, and github.com.
Blockers: none
Proposed changes:
1. `source.json` `description`: it is cut off mid-word at 300 characters ("…For offers on services, cou") and points to `paywalls`/`offers` skills that are not in the collection. Replace it with: "Helps set SaaS pricing and packaging: value metrics, tiers, freemium and trials, willingness-to-pay research, price increases and pricing-page teardowns."
2. `references/pricing-models.md`, "The Low-Price Retention Counterpoint": "Josh Pigford of SpyFu" should become "Josh Pigford of Baremetrics". Pigford founded Baremetrics; SpyFu is not his company. This is a wrong attribution.
3. `references/pricing-models.md`, the same section: "customers who negotiate for a discount tend to churn at roughly **2x** the rate" should become "customers who negotiate for a discount are often reported to churn faster (an operator rule of thumb, not a sourced figure)". Same treatment in `references/tier-structure.md`, where "(40-50% vs. 15-25%)" should become "(often reported as markedly higher; figures vary widely)". These statistics are unsourced.
4. `SKILL.md` line 99: "When early Intercom agonized over pricing, Jason Fried's advice was essentially: just charge $50…" should become "A widely retold piece of founder advice: just charge $50 and see what happens." I could not verify the attribution; keep it only if someone can source it.
Decide: Should agent web fetches (here, the pricing-page teardown) be declared in `capabilities.network`, or is `[]` correct because the skill ships no code? This applies to G3.

## prior-authorization-letter
Verdict: APPROVE AS IS
Checked: Read all files. The upstream diff matches CHANGES.md (promo link removed; US-scope, minimum-necessary, no-submission and not-advice notes added; notice present); LICENSE is verbatim. R23 is satisfied: the skill is labelled not medical advice and a clinician must review and sign. It forbids invented codes, history and citations and does not submit anything.
Blockers: none
Proposed changes: none
Decide: none

## privacy-notice-eu
Verdict: APPROVE WITH CHANGES
Checked: Read all 13 files in full. The upstream diff matches CHANGES.md line by line. Every changed file carries the notice; evals.json carries it in a `modification_notice` key, and the only other difference there is a trailing newline. The Apache-2.0 LICENSE is the skill's own and verbatim. The scanner hit (R13, "login data") is a false positive. The preparer's legal corrections (the Saarland UDZ, the German Art. 8 default of 16, the age rule reversed to "highest", § 26 BDSG tagged contested, FR 5 years) check out. R23 is satisfied: the skill requires counsel or DPO review before publication.
Blockers: none
Proposed changes:
1. `SKILL.md` line 377: "Use `docx-js` for new documents." should become "Use the docx skill's own method for new documents (this skill installs nothing itself)." It contradicts the preparer's edit to `references/templates.md`, and docx-js is an npm package the declaration does not list.
2. `SKILL.md` line 216: delete "but add a note that the controller is in the process of formalizing the agreement". It would publish an unverified statement admitting a compliance gap in a client-facing notice. The gap stays in the delivery summary, which the same bullet already requires.
3. `SKILL.md` line 249: "the privacy notice should reference that a DPIA has been conducted" should become "only if a DPIA has actually been completed, the notice may mention it; GDPR does not require this". As written, it invites a false statement.
4. `SKILL.md` line 314 ("the AI Act requires transparency") and `references/EU_COMMON.md` line 161 ("Applicable from August 2025 onwards"): change both to "Art. 50 AI Act transparency duties (AI interaction, synthetic content) apply from 2 August 2026 to the systems it covers; other AI Act dates are phased and may change under the Digital Omnibus proposal; verify." The current text overstates the scope and gives the wrong date for Art. 50.
5. `references/EU_COMMON.md` age table: verify the Slovenia row. ZVOP-2 (in force 2023) sets 15, as far as I know, not the "16 default". Under the "highest threshold" rule a wrong row matters. Bulgaria (14) and Cyprus (14) could also be added.
6. `evals/evals.json` eval 1 `expected_output`: "6(1)(f) for analytics" should become "consent (Art. 6(1)(a) with ePrivacy/SI 336/2011) for Google Analytics cookies". The eval contradicts the skill's own consent rule for analytics cookies.
Optional: in `references/DE.md` line 126, "Google Analytics 4 with IP anonymization" is a Universal Analytics setting that GA4 does not use; it could read "GA4 (no IP logging by default)".
Decide: none

## process-doc
Verdict: APPROVE AS IS
Checked: Read all files. The upstream diff matches CHANGES.md (CONNECTORS link replaced; wiki publish and tracker tasks now need confirmation); the notice is present; LICENSE is verbatim from the repo root, including the stray junk lines after the Apache terms, which CHANGES.md notes. `destructive_actions` matches the two confirm-first connector actions.
Blockers: none
Proposed changes: none
Decide: none

## punch-list-builder
Verdict: APPROVE AS IS
Checked: Read all files. The upstream diff matches CHANGES.md (promo link removed; North America and contract-governs note added; notice present); LICENSE is verbatim. The content is sound, and inferred fields are tagged `[verify]`.
Blockers: none
Proposed changes: none
Decide: none

## reconciliation
Verdict: APPROVE AS IS
Checked: SKILL.md is byte-identical to upstream at the pinned commit. LICENSE was added verbatim, and CHANGES.md says "No changes" (`modified: false`, which is consistent). The not-advice line and professional review are present (R23). The thresholds are clearly labelled as examples. The terminology is US ("checks"), which is harmless.
Blockers: none
Proposed changes: none
Decide: none

## restaurant-line-cook-service
Verdict: APPROVE WITH CHANGES
Checked: Read all 7 files. The upstream diff matches CHANGES.md (US-values notes in SKILL.md, playbook and vocabulary; the rest-time wording; notices present); LICENSE is verbatim. I re-derived the worked-example arithmetic (46→50 par, 35% pull, 68 demand, 18 shortfall) and it is correct. The UK 8°C/63°C example is correct.
Blockers: none
Proposed changes:
1. `SKILL.md`, Sources, ServSafe line: "ground meat 155°F/15 sec" should become "ground meat 155°F for 17 sec". The current FDA Food Code (3-401.11) and current ServSafe use 17 seconds.
Decide: none

## restaurant-menu
Verdict: APPROVE WITH CHANGES
Checked: Read all files. The upstream diff matches CHANGES.md (honesty rules, de-statisticised template, user-first menu sourcing; notice present); LICENSE is verbatim. It writes `RESTAURANT-MENU-[Name].md`, which matches `write: working-folder`. The preparer's fixes are good, but some upstream text still pulls against them.
Blockers: none
Proposed changes:
1. `SKILL.md`, Description Quality Rubric: "Mentions origin or technique (Sicilian, wood-fired, 36-month aged)" and "Hints at preparation (chef's signature, family recipe)" should become "Mentions true origin or technique, only if the owner confirms it" and "Hints at preparation, using only facts the owner supplied". In Step 4, "origin stories" should become "true origin details (owner-supplied)". In the example table, "add chef story" should become "add the dish's real story, if the owner has one". As written, the rubric still rewards the invented "family recipe" stories that the Honesty rules forbid.
2. `SKILL.md` line 47: "Popularity = % of category orders > category mean" should become "High popularity = item's share of category orders ≥ 70% of (1 ÷ number of items in the category) (Kasavana & Smith's 70% rule); high margin = contribution margin ≥ the category's weighted-average margin." The current wording misstates the named method.
3. `SKILL.md` line 276: "Add 3 strategic add-ons (zero food cost change)" should become "Add 3 strategic add-ons (each has its own food cost; price for margin)". Add-ons such as truffle obviously carry food cost.
4. `SKILL.md` line 277: "Rewrite Plowhorse descriptions, raise prices" should become "Rewrite Plowhorse descriptions; test price rises". This aligns it with "test first" elsewhere.
Decide: none (G3 applies to the WebSearch step).

## restaurant-table-manager
Verdict: APPROVE AS IS
Checked: Read all files. The upstream diff matches CHANGES.md (formula fix, illustrative labels, draft-only SMS, no card numbers, advisory description; notice present); LICENSE is verbatim. I re-checked every corrected figure: 133 covers/$5,985; +17 covers/$750; $540 and $450 no-show costs; about 17% fewer covers. All are right.
Blockers: none
Proposed changes: none (optional: the wait-estimate example in Step 5, item 1, could also be labelled "example only", like the others)
Decide: none

## resume
Verdict: APPROVE WITH CHANGES
Checked: Read all files. The upstream diff matches CHANGES.md (invent-details instruction replaced with placeholders; PDF claim and promo link removed; notice present); LICENSE is verbatim. The pasted-text-as-data line is upstream. The no-fabrication fix is the right call for a document sent to third parties.
Blockers: none
Proposed changes:
1. `SKILL.md`, Inputs: "(rough notes fine; the skill quantifies them)" should become "(rough notes fine; the skill turns them into accomplishment bullets)". The leftover wording contradicts the new "never invent a number" rule.
Decide: none

## review-contract
Verdict: APPROVE AS IS
Checked: Read all files. The upstream diff matches CHANGES.md (CONNECTORS link removed; contract-as-untrusted-data rule added; notice present); LICENSE is verbatim (junk lines noted). R23 is satisfied: the skill says it is not legal advice and calls for counsel review. The CLM step only recommends; it does not act.
Blockers: none
Proposed changes: none (optional: add under Step 2, "Ask which country's law governs; clause norms here (jury and class-action waivers, US-style indemnity practice) reflect common US/UK commercial practice.")
Decide: none

## room-refresh-brief
Verdict: APPROVE AS IS
Checked: Read all files (own work, MIT, "Skilling contributors", `ai-assisted` label). The content is practical and safe. It flags hidden services, load-bearing walls, asbestos and lead, says that regulated trades vary by region, warns renters, gives no brand links (R24), and asks for minimal personal data. The paint formula and spacing guides are correct and labelled as guides.
Blockers: none
Proposed changes: none to content. For the record, at approval: `source.commit` and `review.reviewers` are missing; the schema requires both once the status is `approved`. Fix the checklist path (G1).
Decide: CREDITS.md section 9 asks own skills to say "Written with AI assistance, reviewed by [name]". Should the reviewer's name go in the record or in the page credit?
