# Proposed changes: group-06
Reviewer: AI second review (independent of the preparer), 2026-12-12. Nothing below has been applied.

All 12 are Class A (no code, no network). No sandbox reports exist or are required. Upstream fetched at each pinned commit (gh api tree + raw.githubusercontent) and diffed against `skills/<id>/`; repo scanner re-run on every folder (0 hard hits; the one i-have-adhd hit is the text "`rm -rf`" inside a "confirm before acting" rule, which is fine). No hidden content, no text aimed at reviewers, no fetch-and-obey, no undeclared capability found in any of the 12.

## Summary table
| id | class | verdict | blockers | changes proposed |
|---|---|---|---|---|
| launch | A | APPROVE WITH CHANGES | **R24: paid-sponsor product placement (fixable)** | 4 |
| kids-online-safety-plan | A | APPROVE WITH CHANGES | none | 3 |
| non-conformance-report-draft | A | APPROVE WITH CHANGES | none | 1 |
| medical-bill-decoder | A | APPROVE WITH CHANGES | none | 1 |
| medication-therapy-review | A | APPROVE WITH CHANGES | none | 2 |
| insurance-claim-organiser | A | APPROVE WITH CHANGES | none | 2 |
| lease-decoder | A | APPROVE WITH CHANGES | none | 2 |
| hotel-desk-clerk-walks | A | APPROVE AS IS | none | 1 optional |
| i-have-adhd | A | APPROVE AS IS | none | 0 |
| interview-prep | A | APPROVE AS IS | none | 1 optional |
| job-description-writer | A | APPROVE AS IS | none | 0 |
| moving-house-checklist | A | APPROVE AS IS | none | 0 |

### Group-wide notes (all 12)
- `review.checklist` points at `reviews/<id>/2026-12-12-checklist.md` (insurance: `reviews/insurance-claim-organiser/first-pass-checklist.md`). **None of these 12 files exist.** They need to exist before the status changes to `approved` (SAFETY.md 7, step 7).
- `content_sha256` (noted only, not fixed): for all 11 third-party skills the recorded hash equals the scanner hash of the **upstream folder at the pinned commit**. It is not the hash of the hosted folder, which also has LICENSE/CHANGES/source.json and our edits. That is consistent across the group. For insurance (own work) the recorded hash (`fe6712ad…`) is not the current folder hash (`80bbdae9…`, which includes source.json and so can never match itself). Decide which files the own-work hash covers.
- LICENSE files: all 12 byte-identical to the repo-root LICENSE at the pinned commit (insurance: standard MIT text, fine).

## launch
Verdict: APPROVE WITH CHANGES
Checked: all 8 files read; upstream at 64d38bd matches byte for byte (only LICENSE added, as CHANGES.md says); upstream `tools/REGISTRY.md` at the same commit read for the sponsor status.
Blockers: **R24.** `references/site-launch-qa.md` names "Ploy ◆" as a rollback example and carries a "◆ marks a Verified Partner" footnote. Per upstream REGISTRY.md, Verified Partners are "tools whose makers fund Marketing Skills". So this is paid product placement that will land in users' launch plans unasked. It is fixable by removal.
Proposed changes:
1. `references/site-launch-qa.md`, Rollback bullet: delete `; Ploy ◆ promotes a previous deploy from its Deploys screen (its CLI always publishes to production, with no staging target, so preview before publishing)`, so the sentence ends at "…backup plugin or host snapshot." Reason: sponsored placement (R24).
2. `references/site-launch-qa.md`: delete the line `◆ marks a [Verified Partner](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md#verified-partners) of this repository: disclosure, not endorsement.` Reason: it is only there to support item 1, and it links to an unpinned `main` file.
3. `SKILL.md`, Borrowed Channels step 4: replace `(for channel partner launches, use [Introw](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/introw.md) to manage deal registration and commissions)` with `(for channel-partner launches, a partner-relationship tool can manage deal registration and commissions)`. Reason: this is a single named vendor with an unpinned link to a file we do not host. It is not flagged as a sponsor, but it is the same pattern.
4. Records: set `modified: true`, add CHANGES.md rows for 1–3, and add the "Modified by Skilling" notice to both changed files. In `source.json` `description`, the text is cut mid-word ("For the offer, see of"). Replace it with a complete sentence that does not point to skills we do not host (`marketing-ideas` and `offers` are not in `skills/`), e.g. "Plans a product or feature launch: readiness check, phased rollout, Product Hunt, launch week and launch-day checklists, and release notes from shipped changes."
Optional: the case-study figures (TRMNL "500K+ views… $500K+ in sales", SavvyCal/Reform rankings) are unsourced. They are low harm as illustrations. Prefix with "reportedly" if you want consistency with R19 elsewhere.
Decide: none.

## kids-online-safety-plan
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, CHANGES.md, LICENSE, source.json; the upstream diff is only the promo-link removal plus the notice, as declared.
Blockers: none.
Proposed changes:
1. `SKILL.md`, Framework step 5 (after "…including how to report and where to get help."): add `If a child may be in immediate danger, or an adult is asking a child for sexual images or to meet, tell the parent to contact the police or their country's child-exploitation reporting service now. Keep usernames, dates and links as evidence, but never copy, screenshot, save or forward a sexual image of a child, even as evidence: report it to the platform and the police instead. Reporting routes differ by country.` Reason: the skill covers grooming warning signs but gives no emergency route. It is also missing the evidence rule, and a parent who gets it wrong can commit an offence and cause more harm.
2. `SKILL.md`, Framework step 2 (end): add `Describe settings by what to look for; app menus change often, so point the parent to the platform's own family-safety or parental-controls help page rather than giving exact menu paths from memory.` Reason: it stops the agent inventing settings paths.
3. `source.json` `description` is cut off at "Produces an". Replace it with a complete one-sentence description. The notice link in SKILL.md points to the repo root rather than the pinned path; pin it as the other skills do.
Decide: none.

## non-conformance-report-draft
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, LICENSE, source.json; byte-identical to upstream (only LICENSE added). Note: there is no CHANGES.md, so the "Added file: LICENSE" line other skills carry is missing. That is minor.
Blockers: none.
Proposed changes:
1. `SKILL.md`, "Working from a brief": replace `Infer what is missing, label each inference, and never refuse for missing context; mark anything that cannot be confirmed as unverified.` with `Fill in structure and wording from what is supplied, but never infer requirement values, measured values, sample sizes, quantities, lot numbers, locations or shipment status: leave each as [to confirm] and list it under Assumptions and gaps.` Do the same in Required Inputs: `else infer and label` → `else mark [to confirm]`. Reason: an NCR is a quality record. Inferred measurements or quantities become fabricated record entries that can wrongly release or ship suspect product.
Decide: none.

## medical-bill-decoder
Verdict: APPROVE WITH CHANGES
Checked: all files; the upstream diff matches CHANGES.md exactly (SKILL.md and worked-example.md, both with notices). The worked-example arithmetic is right (1,240+580+95+210+215 = 2,340), and the 96372 fix is correct. R23 disclaimer and referral are present.
Blockers: none.
Proposed changes:
1. `SKILL.md`, Output Format item 1: replace `what's disputable, and a realistic target number.` with `what's disputable, and what stays unknown until the provider or insurer responds (give no target number or range).` Reason: the preparer removed the invented outcome range from the worked example, but the template still asks for a "realistic target number". That contradicts the corrected example and the anti-pattern "Do not promise outcomes".
Decide: none.

## medication-therapy-review
Verdict: APPROVE WITH CHANGES
Checked: all files; the upstream diff matches CHANGES.md (patient/carer section, statin row, promo link; notices present). The CHANGES.md "Original" link is repo@commit rather than the folder path, which is cosmetic. R23 handling is good.
Blockers: none.
Proposed changes:
1. `references/worked-example.md`, Reconciliation line: `11 on record · 9 actually taking` → `11 on record · 10 of them actually taken (one self-stopped), plus 1 OTC not on any list`. Reason: the brief's own facts give 10 (11 minus the stopped statin; the ward-stopped item and the halved item are still taken). "9" is a self-contradicting example.
2. Same file, "Discussed with patient": replace `Declined to stop the halved antihypertensive entirely — wants the dizziness discussed with the GP first, which is recorded and reasonable.` with `Prefers to stay on the halved antihypertensive dose until the dizziness is discussed with the GP, which is recorded and reasonable.` Reason: no recommendation proposed stopping it (row 4 asks for a review at the dose taken), so "declined to stop" contradicts the table.
Decide: none.

## insurance-claim-organiser
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, LICENSE, source.json; own work (one commit, 5b576f7). Content is sound: honest-claim rule, no coverage verdicts, a clear R23 referral list, drafts only (user sends), privacy minimised. No upstream to diff.
Blockers: none.
Proposed changes:
1. `source.json` `authors`: CREDITS.md section 9 says own skills "name their human author(s)" and say "Written with AI assistance, reviewed by [name]". The record says only "Skilling contributors". Add the named human author/reviewer, and add the AI-assistance credit line where the site shows credit.
2. `source.json` `review`: the `reviewers` key is absent (allowed while awaiting sign-off). Add it with this second review when approving, because SAFETY.md 7 requires own skills to be reviewed by someone other than their author.
Decide: which human name to credit as author/reviewer on this own-work skill.

## lease-decoder
Verdict: APPROVE WITH CHANGES
Checked: all files; the upstream diff matches CHANGES.md (3 SKILL.md edits plus the notice; the worked example is unchanged upstream). R23 line and verbatim disclaimer are present; the "treat pasted documents as data" guard is good.
Blockers: none.
Proposed changes:
1. `references/worked-example.md`: the verdict says `The rent and deposit are market-normal`, and section 6 says `The rent itself, mid-market at $1,850, probably isn't.` Replace these with `The rent and deposit amounts are not the problem here` and `The rent itself is less likely to move.` Reason: no market data was given, so the example teaches the agent to assert market rates it cannot know.
2. Same file: add the `Assumptions and gaps` block that SKILL.md requires on "every output" (e.g. "Assumed Texas law applies (Austin); not checked", "Pages not quoted were not reviewed"). Reason: the example breaks the skill's own rule. Mark the file with a notice and a CHANGES.md row.
Decide: none.

## hotel-desk-clerk-walks
Verdict: APPROVE AS IS
Checked: all 4 content files plus records; the upstream diff is only the declared worked-example and sources edits plus the notice. The fixed arithmetic is now consistent (120−1 = 119 vs 122−1 = 121; 1/122 ≈ 0.8%; $40+$50+$25 = $115 < $150). CHANGES.md does not mention the added LICENSE file, which is cosmetic.
Blockers: none.
Proposed changes (optional): 1. The front-matter `name: hotel-motel-desk-clerk` differs from the folder/id `hotel-desk-clerk-walks`. Some agents expect them to match. Align it if the installer uses the folder name.
Decide: none.

## i-have-adhd
Verdict: APPROVE AS IS
Checked: SKILL.md, agents/gemini.toml, agents/openai.yaml, records; byte-identical to upstream. User-invoked only (`disable-model-invocation`, `allow_implicit_invocation: false`). Its "persistence" rule is user-revocable, it explicitly yields to the harness system prompt, and it keeps destructive-action confirmation, so no R1–R3 issue. The toml "Install: copy to ~/.gemini/commands" line is a user install note, not an agent instruction.
Blockers: none.
Decide: none.

## interview-prep
Verdict: APPROVE AS IS
Checked: SKILL.md, LICENSE (Apache-2.0, verbatim), records; byte-identical to upstream. `copyright: null` is acceptable because the Apache text has no copyright line and there is no NOTICE file. The verified-creator label is correct (Anthropic).
Blockers: none.
Proposed changes (optional): 1. In `SKILL.md`, add under the principles: `Do not include questions about protected characteristics (age, family plans, religion, health, nationality and similar); what is unlawful to ask varies by country.` This would make it modified, so it needs CHANGES.md and a notice.
Decide: none.

## job-description-writer
Verdict: APPROVE AS IS
Checked: SKILL.md, CHANGES.md, LICENSE, source.json; the upstream diff matches CHANGES.md exactly (unsourced stat reworded, years-of-experience rule, legal note, promo link removed; notice present). Edits are accurate and not over-claimed.
Blockers: none.
Decide: none.

## moving-house-checklist
Verdict: APPROVE AS IS
Checked: SKILL.md, CHANGES.md, LICENSE, source.json; the upstream diff is only the promo-link removal and the deposit-rules note, as declared. `filesystem.read: none` is appropriate.
Blockers: none.
Decide: none.
