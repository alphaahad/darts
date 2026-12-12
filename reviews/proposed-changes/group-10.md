# Proposed changes: group-10
Reviewer: AI second review (independent of the preparer), 2026-12-12. Nothing below has been applied.

All seven are Class A (instructions only). Every upstream file was fetched at the pinned commit, diffed against `skills/<id>/`, and re-scanned with `scripts/scan_skill.py` (0 hits on every prepared folder). No hidden Unicode, HTML comments, R1–R5 text or encoded content in any of them. For all seven, `content_sha256` equals the hash of the **upstream** folder at the pin. For the modified skills it is not the hash of the files we serve (noted, not fixed). Applies to all seven: `review.checklist` points to `reviews/<id>/2026-12-12-checklist.md`, but no such file exists for any of them. In fact none of the 110 records that set a checklist path has one. That is a gap in the review record across the repo, not a blocker for these skills.

## Summary table
| id | class | verdict | blockers | changes proposed |
|---|---|---|---|---|
| toolbox-talk-generator | A | APPROVE WITH CHANGES | none | 2 (agent must relay the disclaimer; declare the frontmatter removal in CHANGES) |
| travel-itinerary-builder | A | APPROVE WITH CHANGES | none | 2 (don't invent or claim to verify venues; works on its own) |
| variance-analysis | A | APPROVE WITH CHANGES | none | 3 (rate/mix volume term; headcount sub-drivers; CHANGES wording) |
| volunteer-scheduling | A | APPROVE WITH CHANGES | none | 2 (wrong year on the $33.49 figure; author name) |
| whats-for-dinner | A | APPROVE WITH CHANGES | none | 1 (check allergen labels on packaged food) |
| write-grant-application | A | APPROVE AS IS | none | 0 (1 optional cosmetic) |
| write-spec | A | APPROVE WITH CHANGES | none | 1 (insecure SSO account-linking example) |

## toolbox-talk-generator
Verdict: APPROVE WITH CHANGES
Checked: upstream SKILL.md (about 560 lines with an embedded Python class), claw.json and instructions.md read in full. The prepared version is a rewrite into plain instructions that keeps the upstream topics and templates. It removes the code, the "30% fewer incidents" quote and the `pip install` line. LICENSE matches the repo root (MIT, DataDrivenConstruction), and the root NOTICE.md confirms SKILL.md files are MIT. I checked the safety facts: OSHA 6 ft construction trigger, "UK has no minimum height", 10 ft / 50 kV power-line clearance, water every 15–20 min, scaffold tag colours site-specific, "100% tie-off" as site policy. All are accurate and none is presented as universal.
Blockers: none
Proposed changes:
1. `SKILL.md` line 14. The disclaimer is written as text for the reader, but nothing tells the agent to pass it on. Replace the first sentence with: "Tell the user that this is general safety information, not a substitute for their site safety plan, their safety officer, or the law where they work, and that a competent person should approve the talk before it is used." Reason: safety-critical output; the caveat has to reach the user, not just sit in the instructions.
2. `CHANGES.md` row 1 and the notice in `SKILL.md`. Add "removed the `homepage` and OpenClaw `metadata` lines (author website link, python3 requirement) from the frontmatter". Reason: this diff is real but not declared anywhere.
Decide: none

## travel-itinerary-builder
Verdict: APPROVE WITH CHANGES
Checked: all 3 upstream files are byte-identical to ours (unmodified). The MIT licence with the retained Nous Research and Jesse Vincent notices matches upstream. The upstream repo is the author's own persona collection, not an aggregator.
Blockers: none
Proposed changes:
1. `SKILL.md`, step 1. The skill tells the agent to name meal venues, give "realistic transit times", mark "accessible rooms verified" and "step-free routes mapped". Without live data the agent will invent venues and claim checks it cannot make. Add a step 1 bullet: "Only name a venue, opening day or transit time you have from the user or a source you have actually checked; otherwise label it 'to verify' and tell the user to confirm opening hours, closures and accessibility before relying on it." Reason: invented or unchecked facts could leave an ordinary traveller stranded.
2. `SKILL.md`, step 1, "Build day-by-day from the research output". This assumes a companion research skill that we don't host. Change it to "Build day-by-day from what the user has decided (or from destination research, if it has been done)." Reason: the skill must work on its own.
(Either change makes the skill modified: add a CHANGES row, the notice line, and set `modified: true`.)
Decide: none. Optional: whether to keep Nous Research and Jesse Vincent as `original-author`. Upstream credits them only at collection level ("attribution, not runtime dependencies"), so `role` may overstate it. The schema has no better role, so leaving it is acceptable.

## variance-analysis
Verdict: APPROVE WITH CHANGES
Checked: upstream diff matches CHANGES.md, and the notice is present. I re-derived the corrected formulas. Two-way: (ΔV×BP)+(ΔP×AV)=AP·AV−BP·BV. Three-way: Volume + Price + Mix reconcile exactly. Headcount: (ΔHC×BAC)+(ΔAC×AHC) reconciles. The worked examples (+28,000; 50%→48% margin; waterfall percentages 145/73/−36/−64/9/−27) are correct. The R23 line is now an instruction to the agent. The Apache-2.0 LICENSE matches the repo root.
Blockers: none
Proposed changes:
1. `SKILL.md`, Rate / Mix formula block (lines 62–64). Rate + Mix as written reconcile to the total only for blended rates, not for dollar totals: the volume term is missing. Add the line: "For dollar totals also add Volume Effect = (Actual Total Volume − Budget Total Volume) × Sum_i(Budget Rate_i × Budget Mix_i), so Rate + Mix + Volume = Total Variance." Reason: same reconciliation fix as the three-way case.
2. `SKILL.md`, headcount list items 3–5. Since 1 + 2 now equal the total exactly, add under the list: "Items 3–5 explain parts of 1 and 2; they are not extra terms to add on top." Reason: otherwise a user could double-count.
3. `CHANGES.md` row 1. Add "defined Expected Volume_i in the rate/mix formula". Reason: this diff line is not declared.
Decide: none

## volunteer-scheduling
Verdict: APPROVE WITH CHANGES
Checked: upstream diff matches CHANGES.md (name fix and the volunteer-hour line), and the notice is present. LICENSE matches the repo root (MIT, Matt Lindell). The ph-npo plugin is the author's own work: it is not among the forked upstreams in UPSTREAMS.md, and plugin.json names Matt Lindell. The skill only drafts messages; it never sends them.
Blockers: none
Proposed changes:
1. `SKILL.md` line 308. "the 2024 figure was $33.49/hour" is very probably wrong: as far as I know, $33.49 is Independent Sector's value for 2023, published in April 2024. I did not fetch the source to confirm. Change it to "the figure Independent Sector published in 2024 was $33.49/hour". Reason: avoid a wrong-dated figure in grant reports; the wording is correct either way.
2. `source.json` `authors[0].name`. Change "mattlindell" to "Matt Lindell" (the name in LICENSE and plugin.json). Reason: credit accuracy.
Decide: none

## whats-for-dinner
Verdict: APPROVE WITH CHANGES
Checked: upstream diff matches CHANGES.md: the promotional link was removed and the food-safety check added, with the notice present. LICENSE matches the repo root (MIT, Mohit Aggarwal). Allergies are already treated as hard filters.
Blockers: none
Proposed changes:
1. `SKILL.md`, Quality Checks. Add: "- [ ] If someone has an allergy, remind them to check the labels of packaged ingredients (stock, sauces, spice mixes) for hidden allergens and cross-contamination warnings." Reason: the skill builds from whatever is in the cupboard, and hidden allergens in packaged items are the realistic way it could harm someone.
Decide: none

## write-grant-application
Verdict: APPROVE AS IS
Checked: upstream diff matches CHANGES.md (only the `source:` catalogue link removed; notice present). agents/openai.yaml is unchanged and harmless. The CC0 LICENSE matches the repo root. The skill forbids invented statistics and results, defers ambiguous rules to the funder, and needs no capabilities.
Blockers: none
Proposed changes: none. Optional cosmetic: the `Original:` URL in the SKILL.md notice and in CHANGES.md points to the repo root; it could point to `/tree/88b52b6…/skills/write-grant-application` like the other skills do.
Decide: none

## write-spec
Verdict: APPROVE WITH CHANGES
Checked: upstream diff matches CHANGES.md (the CONNECTORS.md link replaced; notice present). The LICENSE is the verbatim repo-root Apache-2.0, including the stray trailing text, which is declared. The connectors are the user's own and read-only, so `network: []` is consistent with the other Anthropic plugin skills.
Blockers: none
Proposed changes:
1. `SKILL.md`, acceptance-criteria checklist example, line 214. "SSO login links to existing account if email matches" models a known account-takeover pattern. Replace it with "SSO login links to an existing account only when the identity provider has verified the email and the organisation's domain is verified". Reason: PMs copy example criteria straight into real specs.
Decide: none
