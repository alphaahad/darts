# Review record: clinical-reports

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES

Checked:
- **Files:** all 39 read in full, plus the sandbox report.
- **Provenance:** all 36 upstream files fetched at `06ce43d`. Only the 4 declared changes and the two notices differ. LICENSE.md matches.
- **Code:** standard library only. No network, no subprocess, no `eval`/`exec`.
- **Scanner:** 0 hits.
- **Rules:** R23 passes (it never diagnoses, and the handoff names the required qualified reviewers). R24 citation removed. R1–R7 clean.

Blockers: none

Proposed changes:
1. **Web fetch at `SKILL.md` line 34.** Replace "Public official guidance may be retrieved separately using only public URLs or generic topic queries; include no patient or unpublished study details." with "Do not browse or fetch web pages. The qualified reviewer checks current public guidance using references/sources.md; never put patient or unpublished study details in any query." Reason: the line contradicts `network: []` (R12). The earlier fix missed it.
2. **Web fetch at `SKILL.md` line 74.** Replace "check the live official source when requirements could have changed." with "tell the user which entries the qualified reviewer must check against the live official source, because requirements may have changed after 2026-09-30." Same reason as change 1.
3. **Input paths in `scripts/_common.py` (`local_input_path`).** Confine inputs to the working folder the same way outputs already are:
   - after `resolve(strict=True)`, require `relative_to((root or Path.cwd()).resolve())`, or raise `ValidationError`;
   - add a `root` parameter to `local_input_path` and `load_json_object`;
   - pass `root=template_directory()` in `generate_report_template.py` (lines 62 and 68);
   - change `SKILL.md` line 120 from "Output paths" to "Input and output paths".

   Reason: the declaration says read is `working-folder`, but any `.json`/`.csv` path is read today, including `~/…`.
4. **US-only rules.** In the `SKILL.md` Privacy section, add: "These are US (HIPAA) methods. Elsewhere, e.g. under EU/UK GDPR, other rules decide whether data is anonymous; Safe-Harbor-style data may still be personal data. The privacy reviewer applies the law that governs the data." In the route table, change the Laboratory row to "42 CFR 493.1291 (US CLIA) and laboratory policy". Reason: US rules are presented as universal.
5. **Notice and CHANGES.md.** Fix the missing comma in the `SKILL.md` line 12 notice ("fetch arXiv), the open-ended…"), extend the notice to cover changes 1–4, and add one CHANGES.md row per change.
6. **Checklist.** Create the missing checklist file.

Decide:
- Change 3: fix it in code (recommended), or widen `filesystem.read` instead?
- Is the evidence enough for Class B? Yes for safety: the scripts ran clean on adversarial inputs, and the code read agrees. Not verified:
  - the `format_adverse_events` success path;
  - success on completed manifests;
  - the output-confinement fix from `d7659d0` (rerun A2 after change 3);
  - agent-behaviour prompts;
  - the dated regulatory facts (ICH E6(R3), E2D(R1), MedDRA 29.1, LOINC 2.83). `validate_trial_report.py` hard-codes the E6(R3) date, so re-review within 12 months.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class B: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/clinical-reports/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
