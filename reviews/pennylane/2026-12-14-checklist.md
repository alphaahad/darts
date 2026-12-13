# Review record: pennylane

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: PennyLane 0.45.1 quantum circuits/QML guide with pinned packages and optional cloud hardware backends; only needs R24 removal.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 126-141).

## Automated scan
`python -I scripts/scan_skill.py skills/pennylane --json`: `hard_failures = 0`, `content_sha256 = f6c32ab53047506c7f8b67a9786073fdd6e0f5b076e8fdf36bfd1ee36417566f`.

## Limits of this review
- Class C: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
