# Changes from the original

**Skill:** `customer-success-manager`
**Original:** https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/business-growth/skills/customer-success-manager @ `40b19f35dbeb989f87fae219f700cbc7af635a61`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `scripts/health_score_calculator.py`, `scripts/churn_risk_analyzer.py`, `scripts/expansion_opportunity_scorer.py` | Confined input file paths so any path resolving (after following symlinks) outside the current working folder is refused before opening | Sandbox testing showed scripts could read arbitrary paths outside the working folder (SAFETY.md checklist C) | not yet |
