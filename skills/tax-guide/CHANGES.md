# Changes from the original

**Skill:** `tax-guide`
**Original:** https://github.com/chrisblattman/claudeblattman/tree/07c6fd5b1d9d59afdf1f5900c19f8939f233a0eb/skills/tax-guide
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Stated that the skill covers US federal returns only and added a pre-check that stops for non-US filers | Scope was implicit; avoids wrong guidance abroad | Not yet |
| 2026-12-12 | `SKILL.md` | Added user-visible 'not tax advice' wording at the start and a 'Before you file' section in the report saying when to see a CPA, enrolled agent or licensed preparer | SAFETY.md R23 (finance/tax is regulated); the disclaimer was only in the design notes | Not yet |
| 2026-12-12 | `SKILL.md` | Corrected 'Most homeowners with a mortgage itemize': since 2018 most filers, including many homeowners, take the standard deduction | Factual accuracy | Not yet |
| 2026-12-12 | `SKILL.md` | Marked the author's website pages and companion skills (/tax-collect, /tax-compile) as optional links for the user, not to be fetched or followed by the agent | SAFETY.md R4 and R24 | Not yet |
| 2026-12-12 | `SKILL.md` | Routing: income_type (c) or (d) now maps to Self-file with care, and "if no rule matches" falls back to it | Fully self-employed users matched no rule | not yet |
| 2026-12-12 | `SKILL.md` | Removed the "New to Claude Code" and "Power user" workflow rows; report steps no longer carry links, which go on one "Optional reading from the skill's author" line | SAFETY.md R24 (author-site links not part of the user's tax steps) | not yet |
| 2026-12-12 | `SKILL.md` | Added a checklist row for other common forms (1099-R, SSA-1099, 1099-G, 1098-T, 1095-A, 1099-SA/5498-SA) | The Q&A never asked about them, so the checklist could be incomplete | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none).
