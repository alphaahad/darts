# Proposed changes: group-07
Reviewer: AI second review (independent of the preparer), 2026-12-12. Nothing below has been applied.

All 12 skills are Class A: instructions only, no code, no network. None has hidden Unicode, HTML comments, encoded content, text aimed at reviewers, or fetch-and-obey instructions. `scan_skill.py` showed 0 hard hits. Its one soft hit (planning-and-task-breakdown, R14, which only reads `CLAUDE.md`/`AGENTS.md` to find the tracker and writes nothing) is a false positive. For all 10 third-party skills, the files at the pinned commit match the local copies apart from the changes CHANGES.md declares. Every changed file carries a modification notice, every LICENSE/NOTICE is a byte-for-byte copy of the repo root, and every `content_sha256` equals the hash of the **upstream** folder at the pin. The two own-work skills hash their local files, excluding `source.json`.

General (all 12, not per-skill blockers): `review.checklist` points to files that do not exist (`reviews/<id>/2026-12-12-checklist.md` or `first-pass-checklist.md`), and `scan_report` is null. Write these records, or null the paths, before approval.

## Summary table
| id | class | verdict | blockers | changes proposed |
|---|---|---|---|---|
| planning-and-task-breakdown | A | APPROVE WITH CHANGES | **filesystem.write declared `none`, but the skill writes `tasks/plan.md` and `tasks/todo.md`** | 2 |
| performance-review | A | APPROVE WITH CHANGES | none | 2 |
| plain-language-check-gov | A | APPROVE WITH CHANGES | none | 4 |
| parent-conference-prep | A | APPROVE WITH CHANGES | none | 2 |
| personal-finance | A | APPROVE WITH CHANGES | none | 2 |
| personal-budget-planner | A | APPROVE WITH CHANGES | none | 3 |
| occasion-speech-helper | A | APPROVE WITH CHANGES (credit only) | none | 1 |
| plain-work-instruction | A | APPROVE WITH CHANGES (credit only) | none | 1 |
| permit-navigator | A | APPROVE AS IS | none | 1 (record-keeping) |
| obsidian-markdown | A | APPROVE AS IS | none | 0 |
| onboarding-plan | A | APPROVE AS IS | none | 0 |
| open-house-plan | A | APPROVE AS IS | none | 0 (1 optional) |

## planning-and-task-breakdown
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md and references/shared/definition-of-done.md read in full. Upstream identical at 57d90c8 (no edits, LICENSE added). Upstream tree has no symlinks. The hash matches upstream.
Blockers: **Undeclared capability (SAFETY.md section 5).** The skill tells the agent to create `tasks/` and write `tasks/plan.md` and `tasks/todo.md`, but `capabilities.filesystem.write` is `"none"`. This is a declaration error, not a fault in the skill, and change 1 fixes it.
Proposed changes:
1. `source.json` → `capabilities.filesystem.write`: `"none"` → `"working-folder"`. Reason: the skill writes plan files in the project.
2. `SKILL.md`, "Task List Target" → "External tracker" bullet: append "Before creating items in an external tracker, show the user the list and get a yes; creating them posts to a shared service." Add a CHANGES.md row and a notice at the top of SKILL.md (`modified: true`). Reason: creating GitHub, Jira or Linear issues is an outward-facing action. Its "never overwrite or delete" rules are good, but creating items has no confirmation step.
Decide: definition-of-done.md names sibling skills that are not in the collection (`incremental-implementation`, `shipping-and-launch`, `code-simplification`, `observability-and-instrumentation`, `/build`). These are harmless dead names. Leave them, or strip them as was done for the mohitagw15856 skills?

## performance-review
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md read. Upstream diff at ac1fedc matches CHANGES.md exactly (connectors note only). LICENSE is verbatim, including the stray trailing text that CHANGES.md notes. The hash matches upstream.
Blockers: none
Proposed changes:
1. `SKILL.md`, Calibration template, "Rating Distribution" table: the `Company Target` cells `~15-20%`, `~60-70%`, `~10-15%` → `[company target, if any]`. Reason: these are invented forced-distribution norms presented as the company's target. An agent will copy them into real calibration docs.
2. `SKILL.md`, "Tips": add "5. **Keep it fair and lawful.** Base ratings on documented work. Leave out health, disability, pregnancy or family leave, age, religion and other protected characteristics. Ratings that lead to a performance plan, pay cut or dismissal should go past HR, because employment law differs by country." Reason: this is HR output about real people, with legal consequences. Upstream has no fairness or escalation line.
Decide: the optional HRIS and project-tracker connectors are described in the text, but the capability schema has no field for them. The same applies to 4 other knowledge-work-plugins skills. Accept `network: []`, since the host's connectors make the calls, not the skill?

## plain-language-check-gov
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md read. Upstream diff at 4063001 matches CHANGES.md (6 edits, all declared). The hash matches upstream. Word counts checked: the original has 49 words, correct.
Blockers: none
Proposed changes:
1. `SKILL.md`, worked-example findings: in the rows `"documentation" – swap list` and `"commencement" – swap list`, change "swap list" to "wordy". Reason: neither word is in the swap table, so the example contradicts the list it teaches.
2. `SKILL.md`, section 2: change "Aim for grade 5 reading age (a 9-year-old can follow)" to "Aim for grade 5 (about age 10 to 11; GOV.UK aims for a reading age of 9)". Reason: a Flesch–Kincaid grade of 5 is not a reading age of 9.
3. `SKILL.md`, "What not to do": add "- For privacy notices, terms or other legal text, have the legal owner check that the rewrite keeps the legal meaning." Reason: the skill targets privacy notices and terms, where plain rewrites can change obligations.
4. `CHANGES.md`: add the line "Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit". Reason: the upstream folder had no LICENSE, and the addition is not recorded.
Decide: none. (The frontmatter `name` stays `plain-language-check` while the id is `-gov`. That is fine and not a finding.)

## parent-conference-prep
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md read. Upstream diff at 17867dc matches CHANGES.md. The hash matches upstream.
Blockers: none
Proposed changes:
1. `SKILL.md`, "Student privacy": add "If the concern may involve special educational needs, a disability, health or safeguarding, do not suggest a diagnosis. Follow school policy and involve the right staff (for example the SEN coordinator, counsellor or safeguarding lead)." Reason: teachers prepping "behaviour" conversations are the likeliest users to have an agent hint at ADHD and similar diagnoses.
2. `CHANGES.md`: record that `LICENSE` was added from the repository root. The upstream folder had none.
Decide: none

## personal-finance
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, NOTICE and LICENSE read. Upstream diff at f444c55 matches CHANGES.md. LICENSE and NOTICE are verbatim. The hash matches upstream. It meets R23: the user-visible disclaimer and the list of when to see a professional are present.
Blockers: none
Proposed changes:
1. `SKILL.md`, "Rules": change "Tax, social insurance and housing-fund rules follow current local regulations." to "Tax, social-insurance, pension and any housing-fund contribution rules depend on the user's country; state that they must be checked locally." Reason: "housing-fund" is a China-specific scheme presented as universal.
2. `SKILL.md`, step 3: append "If no spreadsheet tool is available, give the same sheets as tables (or CSV) and say so." Reason: as written, the skill fails silently on hosts with no Excel tooling.
Decide: none

## personal-budget-planner
Verdict: APPROVE WITH CHANGES
Checked: all 4 skill files read. Upstream diff at f9a456b matches CHANGES.md. I recomputed the corrected example and it is right: $3,320 spent; $2,325, $695 and $780 sum to $3,800; $980 after month 1. The hash matches upstream.
Blockers: none
Proposed changes:
1. `source.json` → `authors[0].name`: `"JayRHa"` → `"Jannik Reinhard (JayRHa)"`. Reason: the LICENSE names Jannik Reinhard as copyright holder, and CREDITS asks for the real author's name.
2. `SKILL.md`, "When to use vs. not": add "Tell the user once, near the start, that this is budgeting education, not licensed financial advice." Reason: the disclaimer is currently for the agent only. personal-finance shows it to the user, and the two should be consistent. This needs a notice and a CHANGES row.
3. `CHANGES.md`: record that `LICENSE` was added from the repository root.
Decide: none

## occasion-speech-helper
Verdict: APPROVE WITH CHANGES (credit only; the content is good and honest: no invented memories, gentle with grief)
Checked: SKILL.md, LICENSE and source.json read. The hash matches the local files.
Blockers: none
Proposed changes:
1. `source.json` → `authors`: name a human author and add the CREDITS.md section 9 line "Written with AI assistance, reviewed by [name]". Reason: section 9 requires own skills to name their human author(s). "Skilling contributors" is not a name.
Decide: who is the named author? They must not be its only reviewer (SAFETY.md section 2.7).

## plain-work-instruction
Verdict: APPROVE WITH CHANGES (credit only; the content is strong: never invent numbers, gaps marked `[CHECK]`, lock-off as its own step, draft until approved)
Checked: SKILL.md, references/layout.md and source.json read. The hash matches the local files.
Blockers: none
Proposed changes:
1. `source.json` → `authors`: same as occasion-speech-helper (named human, plus the "Written with AI assistance, reviewed by [name]" line).
Decide: the named author (same question as above).

## permit-navigator
Verdict: APPROVE AS IS
Checked: SKILL.md read. Upstream diff at 17867dc matches CHANGES.md (promo link and "Related" wiki-links removed). The hash matches upstream. It hedges every permit, routes to the authority and says it is not legal or code advice.
Blockers: none
Proposed changes:
1. `CHANGES.md`: record that `LICENSE` was added from the repository root (record-keeping only).
Decide: none

## obsidian-markdown
Verdict: APPROVE AS IS
Checked: SKILL.md and 3 references read. Identical to upstream at 9c9560a, LICENSE verbatim, hash matches. The syntax is accurate against Obsidian's docs as I know them. The only links are to help.obsidian.md, as references.
Blockers: none
Proposed changes: none
Decide: add the `verified-creator` label? `obsidianmd` is Obsidian's official org, which fits CLAUDE.md's "official publisher of the tool".

## onboarding-plan
Verdict: APPROVE AS IS
Checked: SKILL.md read. Upstream diff at 17867dc is only the declared promo-link removal and its notice. The hash matches upstream.
Blockers: none
Proposed changes: none
Decide: none

## open-house-plan
Verdict: APPROVE AS IS
Checked: SKILL.md read. Upstream diff at 17867dc matches the 3 CHANGES.md rows. The added fair-housing list is correct for the US Fair Housing Act. The consent wording is sound. The hash matches upstream.
Blockers: none
Proposed changes: none. (Optional: soften the unsourced "leads go cold within a day" and "most attendance comes from the days-before push" to "quickly" and "much of".)
Decide: none
