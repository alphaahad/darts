# Review record: app-privacy-policy-generator

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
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

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
