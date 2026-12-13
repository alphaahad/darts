# Review record: primekg

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: PrimeKG CSV query skill (982 MB download from Harvard Dataverse); needs R24 removal, SPDX license fix, and R23 consultation note.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 155-170).
- Set valid SPDX license 'MIT' in SKILL.md frontmatter (currently 'Unknown').
- Add explicit R23 instruction telling the agent to state when a qualified clinician should be consulted.

## Automated scan
`python -I scripts/scan_skill.py skills/primekg --json`: `hard_failures = 0`, `content_sha256 = e1b4c13fcad418de41b2a72084e54ba9e56143b1027f6ad05af33f3dff2c7b6b`.

## Limits of this review
- Class C: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
