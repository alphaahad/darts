# Review record: phylogenetics

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Local MAFFT/IQ-TREE/FastTree/ETE3 wrapper with no R24; needs R11 package pinning and SPDX license fix.
Fixes applied:
- Pin numpy, six, and PyQt5 in SKILL.md:38,40 and scripts/phylogenetic_analysis.py:197 (R11).
- Set valid SPDX license 'MIT' in SKILL.md frontmatter (currently 'Unknown').

## Automated scan
`python -I scripts/scan_skill.py skills/phylogenetics --json`: `hard_failures = 0`, `content_sha256 = 402cbc3e167cd64f96d05872bfcb1559e6ae426b180fd8016e0fbf5c932b6dbc`.

## Limits of this review
- Class B: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
