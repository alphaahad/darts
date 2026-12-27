# Changes from the original

**Skill:** `api-design-reviewer`
**Original:** https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/api-design-reviewer @ `40b19f35dbeb989f87fae219f700cbc7af635a61`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-27 | `scripts/api_scorecard.py` | Moved score data models and report-formatting methods into sibling modules | SAFETY.md R10 (>1,500 lines per script); no behaviour change | Not yet |
| 2026-12-27 | `scripts/scorecard_models.py` | New module holding `ScoreCategory`, `CategoryScore` and `APIScorecard` moved from `api_scorecard.py` | SAFETY.md R10 (>1,500 lines per script); no behaviour change | Not yet |
| 2026-12-27 | `scripts/scorecard_reports.py` | New module holding the `ScorecardReportMixin` report methods moved from `api_scorecard.py` | SAFETY.md R10 (>1,500 lines per script); no behaviour change | Not yet |
