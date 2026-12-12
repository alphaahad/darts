# Review record: emails

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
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

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
