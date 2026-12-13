# Batch 3 Sandbox Summary (2026-12-14)

Executed on GitHub Actions (`sandbox.yml` / `scripts/sandbox_run.py`) across all **21 Batch 3 Class B/C skills**.

- **Total tested:** 21 (16 Class B, 5 Class C)
- **PASS (full stdlib/script + adversarial verification):** 7 (`idea-refine`, `analytical-method-validation`, `arbor`, `customer-success-manager`, `revenue-operations`, `sales-engineer`, `accessibility-pass`)
- **PARTIAL (missing third-party/Node runtime or instruction-only Class C):** 14
- **Fixes applied during round:** 4 (`customer-success-manager`, `sales-engineer`, `revenue-operations`, `accessibility-pass`) patched in commit `74b7b55` to confine input file paths to the current working folder, then verified `CLEAN` in wave 3.

## Results

| Skill | Class | Outcome | Latest Run ID | Harness Verdict | Exit |
|---|---|---|---|---|---|
| `skill-creator` | B | PARTIAL | `49151286802` | CLEAN | 1 |
| `slack-gif-creator` | B | PARTIAL | `49151659730` | CLEAN | 1 |
| `instrument-data-to-allotrope` | B | PARTIAL | `49151296871` | CLEAN | 0 |
| `scvi-tools` | B | PARTIAL | `49151302107` | CLEAN | 0 |
| `single-cell-rna-qc` | B | PARTIAL | `49151307405` | CLEAN | 1 |
| `constraint-driven-development` | B | PARTIAL | `49151311973` | REVIEW | 0 |
| `idea-refine` | B | PASS | `49151316528` | CLEAN | 0 |
| `13c-metabolic-flux` | B | PARTIAL | `49151320685` | CLEAN | 0 |
| `analytical-method-validation` | B | PASS | `49151325705` | CLEAN | 0 |
| `arbor` | B | PASS | `49151331629` | CLEAN | 0 |
| `arboreto` | B | PARTIAL | `49151336952` | CLEAN | 1 |
| `customer-success-manager` | B | PASS | `49152078354` | CLEAN | 0 |
| `revenue-operations` | B | PASS | `49152087935` | CLEAN | 0 |
| `sales-engineer` | B | PASS | `49152083119` | CLEAN | 0 |
| `govtech-research-plans` | B | PARTIAL | `49151361365` | REVIEW | 0 |
| `accessibility-pass` | B | PASS | `49152093239` | CLEAN | 0 |
| `nextflow-development` | C | PARTIAL | `49151684559` | REVIEW | 1 |
| `ai-seo` | C | PARTIAL | `49151376225` | REVIEW | 0 |
| `competitor-profiling` | C | PARTIAL | `49151380853` | REVIEW | 0 |
| `adaptyv` | C | PARTIAL | `49151385777` | REVIEW | 0 |
| `alphagenome` | C | PARTIAL | `49151689699` | CLEAN | 2 |
