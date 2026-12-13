# Review record: pkpd-modeling

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Local PK/PD modeling suite with strong non-clinical boundary; needs R24 removal, R11 scipy pinning in error messages, and R23 consultation note.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 263-278).
- Pin scipy in install hints in scripts/bioequivalence.py:37, exposure_response.py:44, fit_compartmental.py:49, and tdm_bayes.py:27 (R11).
- Add explicit R23 instruction telling the agent to state when a qualified clinician/pharmacologist should be consulted.

## Automated scan
`python -I scripts/scan_skill.py skills/pkpd-modeling --json`: `hard_failures = 0`, `content_sha256 = df5adbed911c466953de70a87c1c4b7c505050f743af93e091be0c9f2daac935`.

## Limits of this review
- Class B: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
