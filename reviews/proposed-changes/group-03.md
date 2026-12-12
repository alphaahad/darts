# Proposed changes: group-03
Reviewer: AI second review (independent of the preparer), 2026-12-12. Nothing below has been applied.

## Summary table
| id | class | verdict | blockers | changes proposed |
|---|---|---|---|---|
| ab-testing | A | APPROVE AS IS | none | record only: untruncated description |
| anti-defensive-writing | A | APPROVE WITH CHANGES | none | 1 small text pointer |
| app-privacy-policy-generator | A | APPROVE WITH CHANGES | none | 5 (template commitments still unmarked, a stale line, a duplicate sentence) |
| canvas-design | A | APPROVE WITH CHANGES | none | 1 (name the rendering step and say no installs) + record |
| churn-prevention | A | APPROVE WITH CHANGES | none | 4 (one routing row still gates cancel, a CLI/billing confirmation line, a link, a renewal-notice line) |
| code-review-and-quality | A | APPROVE WITH CHANGES | none | 3 (mutation step edits user files, running untrusted PR code, write capability) |
| cold-email | A | APPROVE WITH CHANGES | none | 4 (eval contradicts the confirmation fix, invites/SMS/LinkedIn engagement not covered, missing compliance reference) |
| compliance-check | A | APPROVE AS IS | none | 1 optional factual fix (POPIA) |
| construction-manager-judgment | A | APPROVE AS IS | none | none |
| copywriting | A | APPROVE AS IS | none | record only: untruncated description |
| customer-research | A | APPROVE WITH CHANGES | none | 2 (reference file still says to hide the research purpose; links) + record |
| data-breach-consumer-notice | A | APPROVE AS IS | none | 1 optional |

None of the 12 skills has a blocker or needs to be rejected. All are Class A, so there are no sandbox reports to weigh.

**Checks run on all 12:**
- I downloaded each upstream folder at its pinned commit (gh git-trees API and raw.githubusercontent) and compared it byte for byte with `skills/<id>/`.
- In every skill, the only differences are the files CHANGES.md lists plus the added LICENSE, CHANGES.md and source.json. Each changed file carries the "Modified by Skilling" notice. Each added LICENSE is identical to the repository-root licence at the pinned commit.
- I ran the scanner (`python -I scripts/scan_skill.py`). It found 0 hard failures. Its soft hits were the `.env` and Keychain mentions in a checklist and a template, and one "silently delete" phrase that tells the agent to ask first; all are benign.
- I found no hidden Unicode and no HTML comments.

**Problems in the records, across all 12 skills (fix once):**
1. **Missing checklist files.** `review.checklist` points to `reviews/<id>/2026-12-12-checklist.md`, but none of the 12 folders exists. Either write the checklists or set the field to null until they exist.
2. **The content hash does not cover the hosted files.** In all 12 records, `content_sha256` is the hash of the upstream folder at the pinned commit (same method as scan_skill.py, without our LICENSE, CHANGES.md and source.json). For the 9 modified skills it therefore does not fingerprint the files we actually host. This is noted, not fixed. SAFETY.md section 11 implies a hash of the served files, so consider a second field, e.g. `hosted_sha256`.
3. **Cut-off descriptions.** In ab-testing, copywriting and customer-research, source.json `description` is cut at 300 characters in mid-word ("For page-level conversi", "a declined claim names", "For "). The schema allows 500, and the full frontmatter descriptions are 318, 478 and 331 characters. Copy them in full.

---

## ab-testing
Verdict: APPROVE AS IS
Checked: All files are identical to upstream @64d38bd and LICENSE is the root MIT licence. I spot-checked the sample-size table (1%/10%, 3%/20%, 10%/50%, 20%/100%), the duration example (90/10 allocation gives 20 days) and eval 7 (p ≈ 0.117); all are correct. The p-value and confidence-interval wording follows the ASA statement.
Blockers: none
Proposed changes:
1. source.json `description`: replace the cut-off text with the full SKILL.md frontmatter description (318 characters). Reason: the site shows a mid-word cut.
Decide: none

## anti-defensive-writing
Verdict: APPROVE WITH CHANGES (minor)
Checked: The upstream diff matches CHANGES.md exactly (new section 0 "Honesty limits", description, experiment rule, decision rule 7), and the notice is present. Section 0 is sound and explicitly overrides the rest of the skill.
Blockers: none
Proposed changes:
1. `SKILL.md` section 2, bullet "**Never say you lost.**": after "Judge in order:" insert "(all within section 0: a loss that bears on a claim the paper makes is reported plainly)". Reason: the bullet still reads as an absolute rule, and section 0 is 80 lines away. An agent applying the bullet by itself could still hide an unfavourable result. Record the edit in CHANGES.md.
Decide: none

## app-privacy-policy-generator
Verdict: APPROVE WITH CHANGES
Checked: The upstream diff matches CHANGES.md for SKILL.md and templates.md. The R23 statement ("Say this to the user") and the "Confirm Every Commitment" rule are good fixes. The DPDP, COPPA, ATT and CCPA response figures are broadly right.
Blockers: none
Proposed changes:
1. `templates.md` line 31: it now repeats the sentence on line 29 ("This Privacy Policy explains how…"). Replace it with "If you do not agree with these practices, please do not use the app. [NOTE…]" and keep the existing NOTE. Reason: our edit left a duplicate sentence.
2. `templates.md` §9 "Changes to This Privacy Policy", last line ("Your continued use … constitutes acceptance of the updated Privacy Policy"): add "[NOTE, remove from final document: where GDPR applies, continued use is not consent to new processing that needs consent.]". Reason: this is the same consent-by-use issue the preparer fixed in the intro but missed here.
3. `templates.md`: three blocks are still stated as fact with no confirm marker. Add `[CONFIRM …]` markers to each:
   - §6 Data Security (encryption at rest, access controls, regular review);
   - the COPPA block ("complies with COPPA", "We require verifiable parental consent");
   - §3 "We will notify you of any such change".

   Reason: these are commitments that may be false for the user's app (R19), and SKILL.md says never to assert such statements by default.
4. `SKILL.md` "Confirm Every Commitment", last bullet: replace "Do not copy the template's HTML-style authoring comments into the generated documents." with "Remove every `[NOTE, remove from final document: …]` line from the generated documents, and list any `[CONFIRM: …]` item still open." Reason: the HTML comments were converted to NOTE lines, so the current instruction points at something that no longer exists.
5. `SKILL.md` Step 1 table, row "Health/financial": templates.md has no health or financial sections. Add "(templates.md has no section for this: draft one only from the user's facts, mark it [CONFIRM], and flag it for lawyer review)". Reason: otherwise the agent invents legal text for sensitive data.

Record all five in CHANGES.md and update the notices.
Decide: none

## canvas-design
Verdict: APPROVE WITH CHANGES (minor)
Checked:
- The upstream diff matches CHANGES.md: the R1 wording is fixed, there are no font downloads, and the invented user quote is removed.
- Removing Instrument Serif is the right call. All 52 remaining TTF files have a TrueType header, and every family has its OFL text. IBMPlexSerif-OFL.txt is identical to IBMPlexMono-OFL.txt.
- LICENSE.txt is identical to upstream.

Blockers: none
Proposed changes:
1. `SKILL.md`, after the fonts paragraph (line 112), add: "Render the canvas with a local script using libraries already installed (for example Python with Pillow or reportlab). Do not install packages or download anything without asking the user first." Reason: the skill has the agent write and run rendering code ("Go back to the code") but never names the command. Class A requires the commands to be named and local, and without this line an agent may `pip install` unpinned packages. Record it in CHANGES.md.
2. source.json: `review` has no `sandbox_report` key, unlike the other records. Add `"sandbox_report": null` for consistency.
Decide: Should agent-written rendering code be declared as `executes_code: ["python"]`, or does it stay `false` because the skill bundles no code? Apply one rule across the collection.

## churn-prevention
Verdict: APPROVE WITH CHANGES
Checked: The upstream diff matches CHANGES.md (no false urgency, the $2,000+ row fixed, the Click-to-Cancel rule shown as vacated, the registry link marked for the user only). The health-score maths (70.91) and the ROI maths are correct.
Blockers: none
Proposed changes:
1. `references/cancel-flow-patterns.md` MRR table, row "$500-$2,000/mo | Route to CS before cancel completes": change it to "Offer a CS conversation before cancel completes; self-serve cancel stays available". Reason: this row still gates cancellation behind customer success. It is now stricter than the fixed $2,000+ row and contradicts the same file's "Cannot require a phone call to cancel".
2. `SKILL.md` "Related CLI Tools" (stripe, customer-io, posthog…): add "These are for the user's reference. Do not run them or change billing, retry or dunning settings without the user's explicit confirmation of each change." Reason: the `stripe` CLI can retry charges or change live billing (R16/R21), and nothing currently gates it.
3. `SKILL.md` line 382, the PostHog integration guide link on the main branch: add the same "link for the user only; do not fetch or follow it" wording already used for the registry. Reason: consistency with the R4 fix.
4. `SKILL.md` Pre-Dunning, "Pre-billing notification: Email 3-5 days before charge for annual plans": append "(check automatic-renewal laws: several US states require earlier notice before annual renewals)". Reason: 3–5 days presented as best practice can mean non-compliance. dunning-playbook.md already hedges this point.

Record all four in CHANGES.md.
Decide: none

## code-review-and-quality
Verdict: APPROVE WITH CHANGES
Checked: The upstream diff matches CHANGES.md (`npx --no` plus the "ask before download" paragraph, notice present), and `npx --no` correctly refuses to download. I read all four files in full. security-checklist.md is accurate and conservative.
Blockers: none
Proposed changes:
1. `SKILL.md` Step 2 (line 164), "Invert one condition … run the suite, then restore the file from a copy": prepend "With the user's agreement, and on a clean checkout or a scratch copy," and append "Confirm the file is restored (`git diff` is empty) before continuing." Reason: as written, the agent edits the user's source files unasked. A failed restore leaves a silent bug in the user's code (R16).
2. `SKILL.md` Step 5 (line 209), before "Before you run tests or probes yourself": add "Running a change's tests executes its code. For a pull request from someone outside the team, ask the user before running anything from it." Reason: reviewing a stranger's PR by running its test suite runs untrusted code on the user's machine.
3. source.json `capabilities.filesystem.write`: change `none` to `working-folder`. Reason: the mutation step writes to project files, and SAFETY.md section 5 treats an undeclared capability as grounds for rejection.

Record 1–2 in CHANGES.md.
Decide: Running the project's own test suite and `git status` are ordinary local commands. Confirm this stays Class A with `executes_code: false`, consistent with how other review skills are classed.

## cold-email
Verdict: APPROVE WITH CHANGES
Checked: I read all 16 skill files and the evals. The upstream diff matches CHANGES.md for SKILL.md, deliverability.md, linkedin-outreach.md and reply-handling.md (notices present). The R20 evasion advice is removed, there are no invented sender personas, and every send needs confirmation. I spot-checked the readout Poisson maths (0.32 → 73%, 0.96 → 38%); it is correct.
Blockers: none
Proposed changes:
1. `evals/evals.json` id 9 `expected_output`: delete "and keep a human sending this kind of reply unless an agent has proven accuracy". Reason: it contradicts the R21 fix, which says every reply is confirmed, always. Unmodified evals still encode the old autonomous-reply rule. Record the change in CHANGES.md; JSON cannot carry the notice line, so note that in CHANGES.md.
2. `SKILL.md` "Before You Send" confirmation paragraph: extend "Every outgoing email, follow-up, LinkedIn request or message, and reply" to include "calendar invites, SMS or WhatsApp messages, and public LinkedIn actions (comments, reactions, follows)". Reason: reply-handling.md says "Send the calendar invite immediately" and "Reminder … by SMS", and linkedin-outreach.md and multichannel-cadence.md have the agent comment on posts. These are outward actions that the current rule does not clearly cover (R21).
3. `SKILL.md` line 177 and `references/deliverability.md` line 66 both point to "the prospecting skill's compliance reference", which is not in this collection. Append: "If that skill is not installed, tell the user to check the anti-spam and data-protection rules for every recipient country (for example CAN-SPAM, CASL, PECR and GDPR) before sending." Reason: the only legal guidance otherwise points to a file the user does not have.
4. (Optional) Make the consent-country list consistent. benchmarks.md says "Germany and Austria", while SKILL.md and deliverability.md say "Germany and Italy". Use "Germany, Austria and Italy" in all three.

Note (no change): the Tools table names Truelist with "built by this repository's maintainer; say so if you name it". This is listed as an option with disclosure, not inserted into output, so it is acceptable under R24.
Decide: none

## compliance-check
Verdict: APPROVE AS IS
Checked:
- The upstream diff matches CHANGES.md: the CONNECTORS.md link is removed, and GDPR and UK GDPR now read 1 month +2 (correct under Art. 12(3)).
- The not-legal-advice line and the "Further Review Recommended" output section satisfy R23.
- These figures are correct: CCPA 10 business days, 45 days +45; LGPD 15 days; 2021 SCCs and their modules.

Blockers: none
Proposed changes:
1. (Optional) "Other Key Regulations" table, POPIA row: "required registration of processing" → "Information Officer registration; prior authorisation for some processing". Reason: as written, it overstates what POPIA requires.
Decide: The upstream root LICENSE, kept verbatim as CHANGES.md says, has unrelated junk text after the Apache terms ("Syntax-file, code seperations…"). It came from an outside contributor's PR #193 merged on 2026-04-28. It is harmless. Keep it verbatim, or ship the clean Apache-2.0 text from the repo's initial commit (7c35640)?

## construction-manager-judgment
Verdict: APPROVE AS IS
Checked:
- The upstream diff matches CHANGES.md and all three changed files carry the notice.
- The worked example is now internally consistent: a 7-day repair against 2 normal days is a 5-day slip, minus 3 days recovered leaves a 2-day slip. The costs add up: $7,600 + $4,200 = $11,800, leaving $73,200 (86%).
- The liquidated-damages entry is now accurate.
- The OSHA wording is regionalised, and there is a not-professional-advice line.
- I read red-flags.md and it raised no concerns.

Blockers: none
Proposed changes: none
Decide: none

## copywriting
Verdict: APPROVE AS IS
Checked:
- All files are identical to upstream @64d38bd (`modified: false` is correct).
- I read all three references and the evals.
- The Profound adaptation is credited in the text, and the Profound repo exists under MIT.
- The skill is strong on not inventing claims.

Blockers: none
Proposed changes:
1. source.json `description`: replace the cut-off text with the full frontmatter description (478 characters).
2. (Optional) source.json `authors[1].name` reads "Profound (skills-marketing-library, MIT; adapted in part, credited in the skill text)". Shorten it to "Profound (skills-marketing-library)" so the credit line renders cleanly. The note belongs in CHANGES.md, which already has it.

Note (no change): the "+81% conversions…" figures cite the author's own book *Founding Marketing*. They are attributed, not inserted into user output, so this is not an R24 problem.
Decide: none

## customer-research
Verdict: APPROVE WITH CHANGES
Checked: The upstream diff matches CHANGES.md: one consent paragraph in Mode 3, with the notice. The skill already treats fetched reviews and posts as untrusted data. I read both references and the evals.
Blockers: none
Proposed changes:
1. `references/interviews-and-surveys.md`, "The First Rule of Customer Research": append "Casual is about tone, not about hiding the purpose: still tell people who you are, why you are talking to them and how their answers (and any recording) will be used. See 'Consent and recording' in SKILL.md." In "Outreach email template" Notes, change "Never say 'customer research study.'" to "Avoid formal 'research study' framing, but be honest about why you are asking." Add the notice line and record the change in CHANGES.md. Reason: the file SKILL.md tells the agent to load before any interview still says "you do not talk about customer research". That contradicts the consent fix, which only went into SKILL.md.
2. `references/source-guides.md`: the ScrapeCreators guide link (line 285) and the SparkToro tools link (line 357) are main-branch links with no marking. Mark them "for the user only; do not fetch or follow". Also add after the ScrapeCreators line: "Bulk scraping may break the platform's terms; check them first." Reason: consistency with the R4 fixes in churn-prevention and cold-email; the warning is about platform terms.
3. source.json `description`: replace the cut-off text with the full frontmatter description (331 characters).
Decide: Mode 2 has the agent browse public sites (Reddit, G2) with its own web tools, while the record says `network: []`. Confirm the collection-wide rule that the host agent's own browsing does not count as the skill's network capability.

## data-breach-consumer-notice
Verdict: APPROVE AS IS
Checked: The upstream diff matches CHANGES.md: "legally compliant" and "satisfying" are reworded, a not-legal-advice line is added, and the editing log is removed. The repo-root Apache LICENSE is identical, and the repo has no NOTICE file. These are all correct: fraud alert propagation, the separate freeze at each bureau, HIPAA's 60-day ceiling not overriding shorter state deadlines, and the hedged substitute-notice threshold. Counsel review is required in three places, which satisfies R23.
Blockers: none
Proposed changes:
1. (Optional) `SKILL.md` Guidelines: add "Tell the user, with the draft, that it is not legal advice and must be reviewed by an attorney in each affected jurisdiction before it is sent, and do not ask for or repeat full SSNs or account numbers in the conversation." Reason: this makes the R23 statement something the agent says to the user, matching app-privacy-policy-generator, and keeps sensitive data out of the chat.
Decide: none
