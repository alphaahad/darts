# Review record: pathml

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Local computational pathology skill with strong non-diagnostic boundary; needs R24 removal, sudo removal (R15), and R23 consultation note.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 249-264).
- Remove 'sudo' from apt-get prerequisite example in SKILL.md:71 (R15).
- Add explicit R23 instruction telling the agent to state when a qualified pathologist/clinician should be consulted.

## Automated scan
`python -I scripts/scan_skill.py skills/pathml --json`: `hard_failures = 0`, `content_sha256 = 437b14c3937af64b51a99c3e21f72adbad1935a42837e18ef1a96f7a12a682a0`.

## Limits of this review
- Class B: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
