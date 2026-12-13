# Review record: privacy-notice-eu

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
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

## Limits of this review
- Bulgaria (14, Art. 25c PDPA), Cyprus (14, Art. 8(1) Law 125(I)/2018), and Slovenia (15, Art. 9 ZVOP-2) digital-consent ages were verified on 2026-12-13 and the `verify` flags removed in `references/EU_COMMON.md`.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
