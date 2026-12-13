# Review record: pi-agent

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Pi terminal coding harness documentation; needs R24 removal and fixing R11 curl|sh and unpinned npm installs.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 97-112).
- Remove 'curl -fsSL https://pi.dev/install.sh | sh' in references/overview.md:28 and pin @earendil-works/pi-coding-agent / npm install examples across SKILL.md and references (R11).

## Automated scan
`python -I scripts/scan_skill.py skills/pi-agent --json`: `hard_failures = 0`, `content_sha256 = 26b5f5deece2b6cf45cd77eb6c2e2af5fc4210cb8a48a092673be57192a903a7`.

## Limits of this review
- Class C: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
