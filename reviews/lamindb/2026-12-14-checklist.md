# Review record: lamindb

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied and verified with `scripts/scan_skill.py` on 2026-12-14; `hard_failures == 0`).

## Fixes applied
- Added R23 instruction to consult a qualified professional for clinical or regulated data use and removed R24 citation block.

## Limits of this review
- Class A: instructions-only skill; no executable code.
- No agent-behaviour tests (SAFETY.md section 10) were run.
- `content_sha256` (`13c2aa6d37b2dc3b41e5246bbd379058b9fe6f86c90ddb510c3480df482e132d`) is the scanner hash of the prepared `skills/lamindb` folder after fixes.
