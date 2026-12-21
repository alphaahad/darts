# Review checklist: `sec-edgar`

- **Skill:** SEC EDGAR (`sec-edgar`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/barrios88/barrios-skills @ `680c98370381593141bf1d39da4353354958e2f0` (path `skills/research-tools/sec-edgar`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 John Barrios
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1069 B); SKILL.md (3647 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/sec-edgar/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings)
- **Category (final):** primary `finance/investment-research`, also `['education/researchers', 'data/analyst']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["sec.gov"], "credentials": ["SEC_EDGAR_USER_AGENT"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Added a `## Professional boundary` section (not investment, accounting, tax or legal advice; tell the user when to consult a qualified adviser). Changed files: `SKILL.md`; recorded in `CHANGES.md`, notice at the top of each changed file.
- **Safety notes:** Class C: reaches SEC EDGAR only through the user's SEC EDGAR MCP (or WRDS MCP); `sec.gov` declared. Reads `SEC_EDGAR_USER_AGENT` from the environment for SEC fair access and never writes it to disk. Public filings only, read-mostly. Finance is a regulated market, so the R23 boundary was added.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
