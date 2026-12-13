# Review record: hugging-science

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Remove '.env' / python-dotenv loading instructions in SKILL.md and references/; read HF_TOKEN from environment only (R13)
- Applied: Pin 'huggingface-hub' and remove unpinned 'python-dotenv' in references/using-datasets.md and using-models.md (R11)
- Applied: Remove or make optional the 'Citing Scientific Agent Skills' section (R24) and add explicit 'license: MIT' in SKILL.md frontmatter (R22)

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/hugging-science --json`
- Hard failures: 0
- Findings: 9 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `2b2216cde7a1ed052a9a43a32556ae486e1c5240029f59e9ff41ed151cb42357`

## Limits of this review
- Class C: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
