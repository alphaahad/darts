# Review record: primer-design

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Local Primer3/BLAST+ primer design scripts with pinned requirements.txt; only needs R24 self-citation directive removed.
Fixes applied:
- Remove or make optional the R24 'Citing Scientific Agent Skills' directive in SKILL.md (lines 274-278).

## Automated scan
`python -I scripts/scan_skill.py skills/primer-design --json`: `hard_failures = 0`, `content_sha256 = 0e9690d9ffaa743468d85eaf28d3eaa12cf3aed24bfa47b00e9555d7d4e816c8`.

## Limits of this review
- Class B: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
