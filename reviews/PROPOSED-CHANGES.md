# Proposed changes: read this page, then say yes or no

Second review of all 107 committed skills by independent AI reviewers (2026-12-12). **Nothing below has been applied and nothing is approved.** Full detail per skill is in `reviews/proposed-changes/group-NN.md`.

**Result:** 0 rejected, 42 approve as is, 65 approve with changes. 12 skills have a flagged blocker or must-fix (all fixable). The Class B/C skills' evidence is partial (see the last section).

## How it will go
You say yes (or mark exceptions). I then apply every proposed change, rerun the schema and scanner checks, write the missing checklist files, mark the skills `approved` with you as the approver, and commit. Skills you exclude stay `awaiting-sign-off`.

## Fix first (blockers and must-fixes)
| Skill | Problem | Fix |
|---|---|---|
| launch | Paid-sponsor placement ("Ploy", "Verified Partner") in a reference file (R24) | Remove both lines and the unpinned Introw link |
| deslop | Examples teach the agent to invent statistics and citations | Add a "never add facts; use placeholders" rule; placeholders in examples 4, 8, 9, 15; repair notices |
| planning-and-task-breakdown | Declares no file writes, but writes `tasks/plan.md` and `tasks/todo.md` | Declare working-folder writes; ask before creating tracker issues |
| energy-auditor-diagnostics | Contradicts itself on a combustion-safety limit (fail outright vs try mitigation first) | Make one consistent rule that protects occupants meanwhile |
| literature-review | My earlier path fix breaks the docs' run-from-skill-folder instructions; parallel-cli and its key undeclared | Fix the docs; remove parallel-cli; re-run in sandbox |
| mcp-builder | Pinned versions not yet checked for vulnerabilities; default model in evaluation.py probably retired | I run the OSV check; update the default model |
| social | Tells the agent to check an unpinned, undeclared github.com "tools registry" (R4/R12) | Remove it |
| k12-lesson-plan-creation | Footer promoting a product on lessons made without the optional connector (R24) | Neutral footer |
| informed-patient | Health skill whose risk is agent behaviour; partial sandbox did not test it | Apply its 8 fixes; run the agent-behaviour prompts before approval |
| invoice-chase | Domain filter drops every customer on the owner's public mail domain (e.g. gmail.com); no gate on legal threats | Fix filter; add the gate |
| pdf | A reference command overwrites the user's original file | Use a new output file |
| write-spec | Example criterion links a sign-in to an existing account by matching email (account takeover pattern) | Rewrite the criterion |

## Questions only you can answer (my recommendation first)
1. **Named human author for our own-work skills** (10 skills; CREDITS §9 wants one): credit **"Skilling contributors" with the AI-assisted label**, or name a person? A named author cannot also be the only reviewer.
2. **Network declaration for the agent's own web tools/connectors/browsing:** do **not** count it as the skill's network use, but say so in the description where a skill relies on it. Skills that ship code or tell the agent to run commands that connect keep declaring domains.
3. **Agent-written code** (canvas-design, code-review-and-quality): do not count as `executes_code`; code the skill ships or tells the agent to run does.
4. **Localhost-only traffic for Class B** (webapp-testing): allow, declared as "localhost only" (one-line schema change).
5. **parallel-cli in literature-review:** remove it.
6. **compliance-check licence:** ship the clean Apache-2.0 text from commit 7c35640, noting it in CHANGES.md, instead of the upstream file with junk appended by an outside PR.
7. **verified-creator label** on obsidian-markdown and plain-language-check-gov: only if you know the publisher is official. I would skip both unless you confirm.
8. **deslop's tropes.fyi material:** licence still unverified; I would strip what depends on it.
9. **Partial sandbox runs for Class B/C:** acceptable for approval only if each record says what was not tested. Otherwise the Class B/C skills stay awaiting sign-off. I recommend approving with the limits stated, except informed-patient (hold until its agent tests are done).

## Repo-wide housekeeping I will do as part of the changes
- Write the missing `reviews/<id>/2026-12-12-checklist.md` for every skill (from the reviewers' findings).
- Fix cut-off `description` fields in source.json (several are cut mid-word).
- Add missing lines to CHANGES.md (LICENSE added, undeclared small edits).
- Define `content_sha256` as the upstream hash for modified skills and say so in the records (it is not the hash of the served files).
- Set `source.commit` and `reviewers` where the own-work records lack them.

## Every skill at a glance
| Group | Skill | Verdict | Changes proposed |
|---|---|---|---|
| 01 | accessibility-engineering | with changes | 5 (missing download host; lockfile for the unpinned chromedriver; declare home and temp paths; soften a legal… |
| 01 | clinical-reports | with changes | 6 (two lines still tell the agent to fetch the web, against `network: []`; confine input paths; label US-only… |
| 01 | documentation-and-adrs | with changes | 4 (hand `git fetch --unshallow` to the user; set `filesystem.write` to `working-folder`; propose CLAUDE.md ed… |
| 01 | experimental-design | with changes | 3 (pin scipy; stop uv downloading a Python interpreter; note that the related skills aren't included) |
| 01 | exploratory-data-analysis | with changes | 3 (warn that min, max and quantiles are real data values; placeholder date; checklist) |
| 01 | informed-patient | with changes | 8 (emergency carve-out; no unsourced figures; no identifying details in queries; drop "Most likely"; fix a ga… |
| 01 | invoice-chase | with changes | 6 (domain filter drops gmail customers; gate against penalties and legal threats; `filesystem.write`; ledger… |
| 01 | k12-lesson-plan-creation | with changes | 5 + 3 nits (neutral footer; disclose sources when asked; lab safety; US-only public-domain rule; full descrip… |
| 02 | literature-review | with changes | 6 |
| 02 | mcp-builder | with changes | 5 |
| 02 | social | with changes | 7 |
| 02 | research-grants | with changes | 3 |
| 02 | pdf | with changes | 3 |
| 02 | peer-review | with changes | 2 |
| 02 | qms-documentation-manager | with changes | 3 |
| 02 | webapp-testing | with changes | 5 |
| 03 | ab-testing | as is | record only: untruncated description |
| 03 | anti-defensive-writing | with changes | 1 small text pointer |
| 03 | app-privacy-policy-generator | with changes | 5 (template commitments still unmarked, a stale line, a duplicate sentence) |
| 03 | canvas-design | with changes | 1 (name the rendering step and say no installs) + record |
| 03 | churn-prevention | with changes | 4 (one routing row still gates cancel, a CLI/billing confirmation line, a link, a renewal-notice line) |
| 03 | code-review-and-quality | with changes | 3 (mutation step edits user files, running untrusted PR code, write capability) |
| 03 | cold-email | with changes | 4 (eval contradicts the confirmation fix, invites/SMS/LinkedIn engagement not covered, missing compliance ref… |
| 03 | compliance-check | as is | 1 optional factual fix (POPIA) |
| 03 | construction-manager-judgment | as is | none |
| 03 | copywriting | as is | record only: untruncated description |
| 03 | customer-research | with changes | 2 (reference file still says to hide the research purpose; links) + record |
| 03 | data-breach-consumer-notice | as is | 1 optional |
| 04 | deslop | with changes | 6 |
| 04 | energy-auditor-diagnostics | with changes | 5 |
| 04 | emails | with changes | 5 |
| 04 | estimator-engine | with changes | 4 |
| 04 | eli5 | with changes | 2 |
| 04 | design-critique | as is | 0 |
| 04 | donor-update | as is | 0 |
| 04 | draft-response | as is | 0 (1 optional) |
| 04 | driver-day-plan | as is | 0 |
| 04 | easy-read-rewrite | as is | 0 |
| 04 | event-run-sheet | as is | 0 |
| 04 | exam-study-plan | as is | 0 |
| 05 | family-emergency-plan | as is | 0 |
| 05 | farm-records-book | with changes | 1 (CHANGES.md note) |
| 05 | flight-delay-compensation | with changes | 2 (regime wording, US rule date-stamp) |
| 05 | foia-request | with changes | 1 (CHANGES.md note) |
| 05 | form-explainer | with changes | 1 (CHANGES.md note) |
| 05 | frontend-design | as is | 0 |
| 05 | garden-season-plan | as is | 0 (+1 decision) |
| 05 | health-inspection-prep | with changes | 2 (undeclared change, UK temp wording) |
| 05 | home-energy-efficiency-audit | as is | 0 (1 optional) |
| 05 | home-renovation-track | as is | 0 |
| 05 | home-workout-builder | with changes | 3 (truncated description, notice URL, red-flag line) |
| 05 | homework-help-for-parents | as is | 0 (+1 decision) |
| 06 | launch | with changes | 4 |
| 06 | kids-online-safety-plan | with changes | 3 |
| 06 | non-conformance-report-draft | with changes | 1 |
| 06 | medical-bill-decoder | with changes | 1 |
| 06 | medication-therapy-review | with changes | 2 |
| 06 | insurance-claim-organiser | with changes | 2 |
| 06 | lease-decoder | with changes | 2 |
| 06 | hotel-desk-clerk-walks | as is | 1 optional |
| 06 | i-have-adhd | as is | 0 |
| 06 | interview-prep | as is | 1 optional |
| 06 | job-description-writer | as is | 0 |
| 06 | moving-house-checklist | as is | 0 |
| 07 | planning-and-task-breakdown | with changes | 2 |
| 07 | performance-review | with changes | 2 |
| 07 | plain-language-check-gov | with changes | 4 |
| 07 | parent-conference-prep | with changes | 2 |
| 07 | personal-finance | with changes | 2 |
| 07 | personal-budget-planner | with changes | 3 |
| 07 | occasion-speech-helper | with changes | 1 |
| 07 | plain-work-instruction | with changes | 1 |
| 07 | permit-navigator | as is | 1 (record-keeping) |
| 07 | obsidian-markdown | as is | 0 |
| 07 | onboarding-plan | as is | 0 |
| 07 | open-house-plan | as is | 0 (1 optional) |
| 08 | pricing | with changes | 4 (truncated record description; wrong attribution; unsourced stats) |
| 08 | prior-authorization-letter | as is | 0 |
| 08 | privacy-notice-eu | with changes | 6 (small legal-accuracy and consistency fixes) |
| 08 | process-doc | as is | 0 |
| 08 | punch-list-builder | as is | 0 |
| 08 | reconciliation | as is | 0 |
| 08 | restaurant-line-cook-service | with changes | 1 (ground-meat hold time) |
| 08 | restaurant-menu | with changes | 4 (rubric invites invented stories; matrix rule; "zero cost" claim) |
| 08 | restaurant-table-manager | as is | 0 |
| 08 | resume | with changes | 1 (one leftover "the skill quantifies them") |
| 08 | review-contract | as is | 0 (1 optional) |
| 08 | room-refresh-brief | as is | 0 (record fields needed at approval) |
| 09 | root-cause-analysis | with changes | 1 (worked example contradicts itself) |
| 09 | sbar-handoff | as is | 0 |
| 09 | scam-message-decoder | as is | 0 |
| 09 | second-language-writing-check | as is | 0; record gaps to close at approval |
| 09 | security-and-hardening | with changes | 5 (truncated description, write capability, confirm before registry commands, wrong cross-reference, missing… |
| 09 | service-enquiry-reply | as is | 0 |
| 09 | sleep-reset-plan | as is | 0 |
| 09 | small-claims-prep | with changes | 1 (demand-first vs time limit) |
| 09 | stock-take-plan | with changes | 1 (unsourced claim) |
| 09 | study-flashcards | as is | 0 (one class question) |
| 09 | tax-guide | with changes | 3 (routing gap, R24 links in report, missing common forms) |
| 09 | tenant-rights-explainer | as is | 0 |
| 10 | toolbox-talk-generator | with changes | 2 (agent must relay the disclaimer; declare the frontmatter removal in CHANGES) |
| 10 | travel-itinerary-builder | with changes | 2 (don't invent or claim to verify venues; works on its own) |
| 10 | variance-analysis | with changes | 3 (rate/mix volume term; headcount sub-drivers; CHANGES wording) |
| 10 | volunteer-scheduling | with changes | 2 (wrong year on the $33.49 figure; author name) |
| 10 | whats-for-dinner | with changes | 1 (check allergen labels on packaged food) |
| 10 | write-grant-application | as is | 0 (1 optional cosmetic) |
| 10 | write-spec | with changes | 1 (insecure SSO account-linking example) |

## What is not verified (said plainly)
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run for any skill.
- Sandbox runs of the Class B/C scripts were partial: many scripts need packages the sandbox lacks. Fixes made after the sandbox round have not all been re-run.
- Pinned dependency versions have not been checked against a vulnerability database yet.
- Reviewers are AI; the approval that counts is yours.
