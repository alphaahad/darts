# Proposed changes: group-04
Reviewer: AI second review (independent of the preparer), 2026-12-12. Nothing below has been applied.

All 12 are Class A (instructions only, no code, no network). `scan_skill.py`: 0 hits, 0 hard failures on every folder. Upstream files were fetched at each pinned commit and diffed against `skills/<id>/`; every root LICENSE copy matches upstream byte for byte.

## Summary table
| id | class | verdict | blockers | changes proposed |
|---|---|---|---|---|
| deslop | A | APPROVE WITH CHANGES | **Yes: the examples teach the agent to invent statistics and citations** | 6 |
| energy-auditor-diagnostics | A | APPROVE WITH CHANGES | No (a combustion-safety contradiction should be fixed before sign-off) | 5 |
| emails | A | APPROVE WITH CHANGES | No | 5 |
| estimator-engine | A | APPROVE WITH CHANGES | No | 4 |
| eli5 | A | APPROVE WITH CHANGES | No (record only) | 2 |
| design-critique | A | APPROVE AS IS | No | 0 |
| donor-update | A | APPROVE AS IS | No | 0 |
| draft-response | A | APPROVE AS IS | No | 0 (1 optional) |
| driver-day-plan | A | APPROVE AS IS | No | 0 |
| easy-read-rewrite | A | APPROVE AS IS | No | 0 |
| event-run-sheet | A | APPROVE AS IS | No | 0 |
| exam-study-plan | A | APPROVE AS IS | No | 0 |

**Applies to the whole group (records):**
- G1. None of the 12 `review.checklist` paths exist (e.g. `reviews/deslop/2026-12-12-checklist.md`, `reviews/driver-day-plan/first-pass-checklist.md`). SAFETY.md section 7 says reviewers record what they checked. Create the checklist files, or point the field at a file that exists, before the status becomes `approved`.
- G2. `content_sha256`: for the 9 third-party skills the recorded value equals `scan_skill.py`'s hash of the **upstream** folder at the pinned commit (I reproduced all 9, deslop's included, which still contains `tropes.md`). It does not match the hosted folder. For the 3 own-work skills the recorded hash matches neither the current folder nor anything I could reproduce. Noted, not fixed, as the brief asks.
- G3. Own-work skills (driver-day-plan, easy-read-rewrite, event-run-sheet) have no `source.commit` and no `review.reviewers`. The schema requires both once the status is `approved`. Fill them in at sign-off.

---

## deslop
Verdict: APPROVE WITH CHANGES
Checked: all 9 files read. Upstream diff: `references/tropes.md` deleted and 2 links to it removed from SKILL.md. Nothing else differs. LICENSE matches upstream. Checked the stop-slop licence on GitHub (MIT, "Copyright (c) 2025 Hardik Pandya").
Blockers: **`references/examples.md` puts invented numbers and citations into the "After" text, and nothing in the skill tells the agent not to add facts.** The skill targets manuscripts, grant narratives and peer-review responses, so it would teach the agent to fabricate evidence in a user's scientific work:
- Ex. 4 adds "Each additional week of lead time added roughly 15% to the mean WIS". That figure is not in the "Before" text.
- Ex. 9 adds "When Beaulieu-Jones and Greene re-ran 68 papers from the PharmacoGenomics Knowledge Base, only 40% reproduced". This looks misattributed: as far as I know, that paper is about continuous analysis and did not re-run 68 papers.
- Ex. 15 adds "A 15-person sync with no written agenda averages 47 minutes and produces no decisions (Atlassian, 2019)". I could not verify it, and it looks invented.
- Ex. 8 adds facts that are not in the source ("post-COVID influenza dynamics", "each forecaster chose their own training data").

Proposed changes:
1. `SKILL.md`, rule 5 "Be specific": append "Never add facts, numbers, names, dates or citations that are not in the user's text or given by the user. Where a specific is needed and you do not have it, ask, or leave a marked placeholder such as [specific figure] or [citation]." Reason: stops the agent fabricating evidence.
2. `references/examples.md`, examples 4, 8, 9 and 15: replace the invented specifics in the "After" text with placeholders, e.g. Ex. 9 "…catch errors earlier. [Cite a specific reproducibility study and its figure.]", Ex. 15 "…waste time. [Your own figure or source on meeting length.]". Also add a line at the top of the file: "Specifics in these After examples stand in for facts the author already had. Never invent them." Reason: the examples are what the agent copies.
3. `SKILL.md` has been modified (the tropes.md links were removed) but carries no modification notice. Add `Modified by Skilling, 2026-12-12: removed references/tropes.md and links to it (third-party licence unverified). Original: https://github.com/stephenturner/skill-deslop/tree/a906154bef375d9d49ed2ad7da13b2db16f0d3d2`, and the same kind of notice on `examples.md` once change 2 is made. Reason: CREDITS.md section 6.2.
4. `CHANGES.md`: delete "No changes to the author's files." and add table rows for the tropes.md removal and for changes 1–3. Reason: the file currently contradicts itself.
5. Add stop-slop's MIT notice, e.g. `LICENSE-stop-slop` copied from https://github.com/hardikpandya/stop-slop at a pinned commit, and set `notice_file` in source.json. Reason: the README says the phrase lists, structures, examples, rubric and quick checks "draw from" stop-slop. MIT requires its copyright notice to travel with substantial portions.
6. `source.json` `description` is cut off mid-word ("…\"remove"). Replace it with a complete sentence, e.g. "Removes predictable AI writing patterns (filler, formulaic structures, tropes) from prose and scores drafts for directness and authenticity."

Decide:
- tropes.fyi licence. The README says trope patterns are "integrated throughout the other reference files", and SKILL.md rule 3 still lists them. Deleting `tropes.md` therefore does not fully remove tropes.fyi-derived material. Do you accept the remaining material, which is short pattern names and the author's own wording and is arguably not protectable, or do you ask Ossama Hassanein for permission (CREDITS.md section 7)?
- `README.md` (unchanged upstream text) still lists `tropes.md` and has install links. Keep it verbatim, or add a one-line note that tropes.md was removed?

## energy-auditor-diagnostics
Verdict: APPROVE WITH CHANGES
Checked: all 7 files read. Upstream diff matches CHANGES.md exactly, and each of the 4 changed files carries the notice. I recomputed the worked example (ACH50 13.33, duct 7.78/100 ft², insulation SIR 0.90, duct SIR 1.88, air sealing SIR 3.59, package $1,250 / $228 a year) and it is correct to rounding. The skill is US-specific (BPI, IECC, WAP, ASHRAE 62.2).
Blockers: none hard. **The combustion-safety guidance contradicts itself, and this should be fixed before sign-off.** The SKILL.md heuristic (line 30) says that below -5 Pa with a confirmed spillage failure you "default to failing the appliance outright". The worked example (−7 Pa, spillage fail) and `playbook.md` (line 55) instead say to attempt make-up-air mitigation first. Neither says what protects the occupants in the meantime.
Proposed changes:
1. `SKILL.md` line 30: replace "below -5 Pa with a confirmed spillage failure, default to failing the appliance outright and excluding air-sealing work in that zone until it's resolved" with "below -5 Pa with a confirmed spillage failure, the appliance fails as tested: tell the occupant, follow the program's red-tag or notification rules, and exclude air-sealing work in that zone until a retest passes; a mitigation attempt (make-up air, interlock) may come before replacement". Reason: removes the contradiction and makes clear the appliance is unsafe until retested.
2. `SKILL.md` worked-example Scope of Work (Health & safety line) and `references/playbook.md` "Use:" note under the CAZ table: add "Until the retest passes, notify the occupant, confirm a working CO alarm, and follow the program's red-tag rules." Reason: a spilling water heater stays in service while mitigation is tried.
3. `source.json` `description`: append "(US programs and standards: BPI, IECC, DOE WAP, ASHRAE 62.2)". Reason: region-specific rules should not read as universal.
4. `SKILL.md` line 24 "the single most common finding in WAP quality-control call-backs" and line 33 "the single most common overcorrection": change to "a common finding" and "a common overcorrection". Reason: unsourced superlative claims.
5. `CHANGES.md`: add that the folder was renamed from `energy-auditor` to `energy-auditor-diagnostics`. The frontmatter `name: energy-auditor` was kept, so the two now differ; consider aligning them. Also add that `LICENSE` was copied from the repository root. Reason: CREDITS.md section 6 counts renames, and the LICENSE addition is undeclared.

Decide: none.

## emails
Verdict: APPROVE WITH CHANGES
Checked: all 9 files read, including evals. Upstream diff: only SKILL.md changed, and both changes match CHANGES.md and carry the notice. LICENSE matches upstream. The skill reads `.agents/product-marketing.md` / `.claude/product-marketing.md` from the working folder, read-only, which is consistent with the declaration.
Blockers: none.
Proposed changes:
1. `SKILL.md`, after "Initial Assessment" or at the top of "Tool Integrations": add "This skill drafts. Do not create, schedule, activate or send any email, campaign or sequence in a connected email tool without showing it to the user and getting an explicit yes for that action." Reason: the tool table advertises MCP connectors. The skill never tells the agent to send, but R21 hardening is cheap.
2. `SKILL.md` "Core Principles" (new short item) or `copy-guidelines.md`: add "Send marketing email only to people who opted in where the law requires it, and include a working unsubscribe link and the sender's identity. Rules vary by country (for example CAN-SPAM, GDPR/PECR, CASL), so check local rules." Reason: the skill writes re-engagement and promotional sequences but never mentions consent or unsubscribes.
3. `references/email-types.md` "Pricing Update → Timeline" ("Announce 30-60 days before change…"): prefix with "Typical, not a legal minimum: check the contract and local consumer law." Add the modification notice. Reason: this contradicts `price-change-sequence.md` ("do not invent a universal notice period").
4. `SKILL.md` description and "Related Skills": `onboarding`, `sms`, `lead-magnets`, `popups` and `revops` are not in the collection (`cold-email`, `copywriting`, `churn-prevention` and `ab-testing` are). Make these pointers conditional ("if available"), as was done for exam-study-plan. Reason: dangling references. Eval 6 expects a hand-off to `onboarding`.
5. `CHANGES.md`: add rows for changes 1–4.

Decide: the dated factual claim "Checked December 6, 2026: Google ends third-party 'Send as' in January 2027" (SKILL.md line 345) could not be verified here. Keep it (it is dated and links to Google), or verify it first?

## estimator-engine
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, LICENSE, source.json and CHANGES.md read. Upstream diff reviewed line by line. I recomputed all 4 worked totals and ±15% ranges ($4,875 → $4,144–$5,606; $3,200 → $2,720–$3,680; $1,650 → $1,403–$1,898; $1,750 → $1,488–$2,013) and they are correct. The confirm-before-create/send rule is present (R21 OK). LICENSE matches upstream root.
Blockers: none.
Proposed changes:
1. `CHANGES.md`: also declare (a) removal of the "Insurance claim scoping" use case, (b) "Agent creates formal estimate" reworded to "drafts", and (c) the "One-Shot Recipes" section (3 code blocks) replaced by worked calculations and a batch rule. Reason: these diffs are real but not clearly listed.
2. `SKILL.md` "Configuration", "Copy the config block below into a `pricing_config.json` file or environment variables": change to "Give the agent your own rate card: paste it in chat or keep it in a file in your working folder." Reason: the block is Python, not valid JSON, and environment variables are meaningless for a no-code skill.
3. `SKILL.md` Verification Checklist, "Estimate number format: EST-YYYY-NNNN (sequential)": append "(ask the user for the next number; the agent keeps no counter)". Reason: the agent cannot know the sequence.
4. `SKILL.md` Standard tier table: rows "1,500–2,500" and "2,500–5,000" overlap at 2,500. Change to "1,501–2,500" / "2,501–5,000" (and the same in the Premium table), matching `max_sqft`. Reason: removes ambiguity at the boundaries.

Decide: none.

## eli5
Verdict: APPROVE WITH CHANGES (record only)
Checked: SKILL.md identical to upstream; LICENSE matches the upstream root (no copyright holder named, which source.json reflects). Content is sound.
Blockers: none.
Proposed changes:
1. `source.json` `description` is cut off mid-word ("…to a specific per"). Replace with "Explains any topic, code, concept or error at the level of a chosen audience (a child, a student, a manager, a parent)."
2. Optional, `SKILL.md` "Important Reminders": after the "80% accuracy" bullet, add "For health, legal, money or safety topics, do not simplify away warnings or limits; say when to ask a professional." This needs a modification notice, a CHANGES.md row and `modified: true`. Reason: ruthless simplification can mislead on those topics.

Decide: whether to make optional change 2. With it, the upstream text no longer stays untouched.

## design-critique
Verdict: APPROVE AS IS
Checked: the upstream diff is exactly the declared CONNECTORS.md replacement, with the notice present. LICENSE matches upstream root. Connectors are read-only, and the critique framework is sound.
Blockers: none. Proposed changes: none. Decide: none.

## donor-update
Verdict: APPROVE AS IS
Checked: the upstream diff is exactly the declared changes (promo link removed, consent/no-invented-people line), with the notice present. The skill marks invented figures for replacement and never presents them as real. Nothing is sent.
Blockers: none. Proposed changes: none. Decide: none.

## draft-response
Verdict: APPROVE AS IS
Checked: the upstream diff is exactly the declared connectors note, with the notice present. Drafts only. Connector text is treated as data. The "Things to verify" notes exist.
Blockers: none. Proposed changes: none.
Optional: templates assert actions ("I've confirmed the issue and escalated it", "I discussed this with our product team", "I've documented your request"). Consider adding to Quality Checks: "Only state actions (escalated, discussed, logged) the user confirms have happened."
Decide: none.

## driver-day-plan
Verdict: APPROVE AS IS
Checked: own work, MIT, Skilling contributors. Read in full. It has no-reading-while-driving, hours rules that vary by country, minimal personal data, drafts only, and fatigue/safety limits. Sensible.
Blockers: none. Proposed changes: none (see G1/G3). Decide: none.

## easy-read-rewrite
Verdict: APPROVE AS IS
Checked: own work, MIT. Read in full. It keeps meaning, runs a key-facts check, lists what was left out, says the original still applies for legal, medical and money letters, and gives no new advice. Sound.
Blockers: none. Proposed changes: none (see G1/G3). Decide: none.

## event-run-sheet
Verdict: APPROVE AS IS
Checked: own work, MIT. Read in full. It does not book, pay or contact anyone, tells the user to confirm emergency procedures with the venue rather than inventing them, says permits and rules vary by place, and does no unasked promotion.
Blockers: none. Proposed changes: none (see G1/G3). Decide: none.

## exam-study-plan
Verdict: APPROVE AS IS
Checked: the upstream diff is exactly the 3 declared changes (unpinned `npx` line removed, web link removed, sibling pointer made conditional), with the notice present. The methods advice (active recall, spacing, practice tests, sleep) is sound.
Blockers: none. Proposed changes: none. Decide: none.
