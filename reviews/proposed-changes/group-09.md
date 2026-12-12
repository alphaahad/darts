# Proposed changes: group-09
Reviewer: AI second review (independent of the preparer), 2026-12-12. Nothing below has been applied.

All 12 are Class A (no bundled code run by the agent, no network), so no sandbox reports apply. For every upstream skill I fetched the pinned commit with `gh api` and diffed it file by file against `skills/<id>/`. In every case the only differences are the ones CHANGES.md claims, and each changed file carries the "Modified by Skilling" notice. Every `LICENSE` is byte-identical to the upstream repo-root licence. I re-ran the scanner on all 12: no hard hits; the security-and-hardening hits are explanatory text. `content_sha256` is the scanner hash of the **upstream** folder at the pinned commit for all 11 upstream skills (I recomputed it and it matches). For the own-work skill it is the hash of the folder **without** `source.json`. Noted, not changed.

## Summary table
| id | class | verdict | blockers | changes proposed |
|---|---|---|---|---|
| root-cause-analysis | A | APPROVE WITH CHANGES | none | 1 (worked example contradicts itself) |
| sbar-handoff | A | APPROVE AS IS | none | 0 |
| scam-message-decoder | A | APPROVE AS IS | none | 0 |
| second-language-writing-check | A | APPROVE AS IS (content) | none | 0; record gaps to close at approval |
| security-and-hardening | A | APPROVE WITH CHANGES | none | 5 (truncated description, write capability, confirm before registry commands, wrong cross-reference, missing skills) |
| service-enquiry-reply | A | APPROVE AS IS | none | 0 |
| sleep-reset-plan | A | APPROVE AS IS | none | 0 |
| small-claims-prep | A | APPROVE WITH CHANGES | none | 1 (demand-first vs time limit) |
| stock-take-plan | A | APPROVE WITH CHANGES | none | 1 (unsourced claim) |
| study-flashcards | A | APPROVE AS IS | none | 0 (one class question) |
| tax-guide | A | APPROVE WITH CHANGES | none | 3 (routing gap, R24 links in report, missing common forms) |
| tenant-rights-explainer | A | APPROVE AS IS | none | 0 |

**Across the group (record-keeping, not skill content):**
- X1. `review.checklist` points to `reviews/<id>/...` for all 12, but none of those folders or files exist. Create the checklists, or set the field to the real record, before approval.
- X2. `LICENSE` was added to the skill folder (it was not in the upstream folder) for sbar-handoff, scam-message-decoder, stock-take-plan and tenant-rights-explainer, but their CHANGES.md does not say so. root-cause-analysis, sleep-reset-plan, small-claims-prep, tax-guide and security-and-hardening do. Add the line `Added file: LICENSE, copied verbatim from the repository root at the pinned commit (the original skill folder had none).` to those four CHANGES.md files. service-enquiry-reply has no CHANGES.md for the same situation. That is acceptable because `modified: false` is true of the author's files, but it is inconsistent with security-and-hardening.

## root-cause-analysis
Verdict: APPROVE WITH CHANGES
Checked: all 9 files. The upstream diff matches CHANGES.md: boilerplate replaced, the SQL template and the fake-success script removed, and the notice is present. The LICENSE matches the repo root. The content is short but sound.
Blockers: none
Proposed changes:
1. Change the root-cause line in two places. In `SKILL.md` line 56 and in `references/the-5-whys-technique.md` line 22, replace `Root Cause: Load testing environment under-provisioned` with `Root Cause: Load testing environment does not use production-like data volume`. Reason: Whys 4 and 5 are about missing production-like data, not under-provisioning, so the example's conclusion contradicts its own chain. The reference file then needs the notice and a CHANGES.md row.
2. (Optional) In `source.json`, change `audience` from `["professional","everyone"]` to `["professional"]`. Reason: every example is a software or production incident.
Decide: none

## sbar-handoff
Verdict: APPROVE AS IS
Checked: SKILL.md, agents/openai.yaml and LICENSE (CC0, matches the repo root). The diff matches CHANGES.md. Provenance: `hodios-dist` is the bot-built distribution of the same organisation's `hermes-hq/hodios`, whose README licenses all content CC0-1.0, so it is the original author and not an aggregator. R23 is met: the skill adds no clinical judgement, escalates deterioration, and has the user de-identify the notes first.
Blockers: none
Proposed changes: none. A cosmetic point only: line 48 ("what to bring to that appointment") is patient-facing wording in a clinician tool. It is harmless.
Decide: none

## scam-message-decoder
Verdict: APPROVE AS IS
Checked: SKILL.md. The diff matches CHANGES.md: the promo link is removed, the gift-card absolute is narrowed, and a do-not-open-links line is added. The advice is accurate: verify by an independent channel, no shame, recovery is not promised, and reporting bodies are flagged as varying by jurisdiction.
Blockers: none
Proposed changes: none. See X2 for the LICENSE line. A cosmetic point only: the inserted parenthetical on line 22 leaves two bracketed clauses back to back.
Decide: none

## second-language-writing-check
Verdict: APPROVE AS IS (content)
Checked: SKILL.md and LICENSE (MIT, "Skilling contributors"). The skill is our own work, so there is no upstream. The content is good: facts are never changed, the skill asks when unsure, it flags official and legal documents for a certified translator, and the user sends the message themselves.
Blockers: none
Proposed changes: none to the skill.
Decide: CREDITS.md section 9 asks own skills to name a human author and to say "Written with AI assistance, reviewed by [name]". The record has only "Skilling contributors" and the `ai-assisted` label. It also has no `source.commit` and no `review.reviewers`. The schema requires both at approval. Who is named, and at which commit is it pinned?

## security-and-hardening
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md and both references in full. The author's files are byte-identical to the pinned commit; only LICENSE was added, and it matches the root. The scanner hits are explanatory (`.env` guidance, install and audit commands in tables). The technical content is careful and correct: the SSRF limits are stated, and the destructive-path code checks out.
Blockers: none
Proposed changes:
1. `source.json` `description` is cut off mid-sentence ("...accepts untrusted data, "). Replace it with: `Hardens code against vulnerabilities: threat modelling, OWASP Top 10 controls, secrets, dependency and supply-chain checks, personal-data handling and LLM-feature risks. Use when building or auditing features that take untrusted input, handle authentication, sessions or personal data, or call third-party services.`
2. In `source.json`, change `capabilities.filesystem.write` from `"none"` to `"working-folder"`. Reason: the skill's purpose is to change the user's code. It also tells the agent to edit `.gitignore` and to write and commit install-script policy (`.npmrc`, `.yarnrc.yml`, `package.json`).
3. In `SKILL.md`, under "Ask First (Requires Human Approval)", add the bullet `- Running package installs or audits (npm/pnpm/yarn install, audit, audit signatures): they contact the package registry and an install can run dependency scripts`. Reason: these are the only agent-run commands that are not local (SAFETY.md checklist B: commands named, local and appropriate, with outward-facing steps confirmed). The `network: []` declaration then stays honest for a Class A skill. Needs the notice, a CHANGES.md row and `modified: true`.
4. In `references/hardening-patterns.md` line 9, replace `For the 2021 ordering, see the quick-reference table` with `For the 2025 numbering, see the quick-reference table`. Reason: the table it points to is explicitly the 2025 edition, so the line is self-contradictory.
5. In `SKILL.md` lines 147 and 152, the skill points to the `observability-and-instrumentation` and `debugging-and-error-recovery` skills, which are not in this collection. Add "(if installed)" after each. Reason: the references dangle.
Decide: none

## service-enquiry-reply
Verdict: APPROVE AS IS
Checked: SKILL.md, byte-identical to the pinned commit, and LICENSE (matches the root). The skill tells the agent to treat source material as data. It gives no price the owner has not set and no technical ruling on regulated work. Gas and electrical hazards are redirected to emergency services first. The user sends the replies.
Blockers: none
Proposed changes: none
Decide: none

## sleep-reset-plan
Verdict: APPROVE AS IS
Checked: SKILL.md. The diff matches CHANGES.md: promo link removed, drowsy-driving line and not-medical-advice line added. The advice is mainstream sleep hygiene (fixed wake time, morning light, an approximately 8-hour caffeine cutoff, and the 20-minute get-up rule). Insomnia and apnea signs are referred to a doctor, and medication is excluded.
Blockers: none
Proposed changes: none
Decide: none

## small-claims-prep
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md. The diff matches CHANGES.md: promo link removed, limitation-period and pre-action check added, and when to get advice. R23 is met. Every jurisdiction-specific point is marked "verify locally".
Blockers: none
Proposed changes:
1. In `SKILL.md` Framework item 1, append: ` If the time limit for bringing the claim is close, do not let the demand's pay-by date run past it: check the deadline first and get advice.` Reason: the skill insists on demand-before-filing (framework, quality check and anti-pattern). A user near the limitation date could follow that advice and lose the claim. The existing note mentions the time limit only in passing.
Decide: none

## stock-take-plan
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md. The diff matches CHANGES.md (web-runner link removed). It is a practical, accurate method: blind counts, a cut-off, investigation before adjusting, and gross and net variance.
Blockers: none
Proposed changes:
1. In the `SKILL.md` anti-pattern `**Do not blame theft first.** Process errors are usually the larger share.`, replace it with `**Do not blame theft first.** Rule out process errors (unbooked deliveries, mis-scans, unit-of-measure mix-ups, misplaced stock) before assuming theft.` Reason: it is an unsourced statistical claim, and published retail shrink surveys often attribute the larger share to theft. The advice stands without the claim.
Decide: none

## study-flashcards
Verdict: APPROVE AS IS
Checked: SKILL.md, README.md, metadata.json, LICENSE (matches the root) and `assets/flashcard-quiz-app.html`, read in full. The diff matches CHANGES.md (data-not-instructions guardrail). The HTML app makes no network requests and loads no external resources. Every inserted string goes through `escapeHtml`. Its only storage is guarded `localStorage` in the user's browser. The SKILL tells the agent to escape `<`, U+2028 and U+2029 when filling the data block.
Blockers: none
Proposed changes: none. A trivial point: the sample deck says Robespierre "led" the Committee of Public Safety, when he was its most prominent member. The agent replaces the sample data.
Decide: the template holds about 260 lines of inline JavaScript that runs in the user's browser, not by the agent. Do you accept this as a "static asset / template" under Class A, as the preparer did? I recommend yes, given the read above. Otherwise it is Class B.

## tax-guide
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md. The diff matches CHANGES.md: US-only scope, user-visible not-tax-advice wording, the "Before you file" section, the corrected claim about itemising, and the no-fetch line on links. LICENSE matches the root. The skill writes `tax-guide-output.md` only after asking, which matches the declared write scope `working-folder`.
Blockers: none
Proposed changes:
1. Routing gap in `SKILL.md` Phase 2. A user who is fully self-employed (`income_type` c), or who has multiple income types (d) with two or fewer 1099s and no complexity flags, matches **no** rule. Under "Self-file with care", add the bullet `` - `income_type` is (c) fully self-employed or (d) multiple types `` and, after the "(If rules conflict...)" line, add `If no rule matches, use Self-file with care.`
2. R24: the workflow table puts the author's site pages into the user's report as steps. Some of them have nothing to do with the user's taxes. (a) Delete the rows "New to Claude Code" (Essentials, How Skills Work) and "Power user" (Architecture Patterns, Starter Templates). (b) In the Phase 3 template section 3, change `Step N: [Action] — [Link to relevant page/skill]` to `Step N: [Action]`, then add one line after the steps: `Optional reading from the skill's author: [matching links]`. Reason: line 168 already says to offer these as optional reading, but the report template still puts them inline.
3. In the document checklist, add a row: `| Other common forms (ask) | 1099-R (pensions, IRA withdrawals), SSA-1099 (Social Security), 1099-G (unemployment, state refund), 1098-T (tuition), 1095-A (Marketplace health insurance), 1099-SA/5498-SA (HSA) |`. Reason: the Q&A never asks about these, so retirees, students and Marketplace enrollees get an incomplete checklist. A missing 1095-A typically blocks a correct return.
Decide: Questions 6 and 7 (Claude Code comfort, Gmail MCP) exist only to route the user to the author's other skills, which are not hosted here. Keep them, or drop them?

## tenant-rights-explainer
Verdict: APPROVE AS IS
Checked: SKILL.md. The diff matches CHANGES.md: web-runner link removed, and an Urgent Situations section added (eviction and court deadlines, safety, not a lawyer). R23 is met. Locality is flagged throughout, and risky self-help such as withholding rent is listed as an anti-pattern.
Blockers: none
Proposed changes: none. See X2 for the LICENSE line.
Decide: none
