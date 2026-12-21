# Second review: `last-30-days-research`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 160 | yes |
| `CHANGES.md` | 15 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 73 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/last-30-days-research/2026-12-18-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/last-30-days-research` (0 hard failures; 0 hits; domain `github.com` from the notice only).

- Risk class: C declared; **A** is the right class. The skill bundles no code and only runs read-only web searches through the agent's built-in search/fetch; SAFETY.md §4 (decision 2026-12-21) keeps read-only built-in search/fetch at Class A. `capabilities.network` lists `reddit.com`, `x.com`, `twitter.com`, which are search *targets* (`site:` filters), not endpoints the skill contacts. Over-classifying is not a safety problem; noted for the record.
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 Mohit Aggarwal); commit `fde8f72d…` pinned; modified per `CHANGES.md` — author's promotional link (`mohitagw15856.github.io`) removed at line 160; confirmed absent from the current file (scan hit was on the pre-modification copy).
  - Instructions are clean: no override/hide/skip text, no reviewer-directed text, no fetch-and-obey, no hidden/encoded content. No shell commands, no file writes.
  - The skill tells the agent not to fabricate URLs, to apply the date window, and to label low-confidence results (lines 121–129, 147–149). Good anti-hallucination framing. It does not tell the agent to obey whatever it reads on Reddit/X — no R4 issue; it treats results as data to report.
  - "When the same point appears on both Reddit and X independently, treat it as strong signal — it's likely true" (line 102) is a methodology overstatement (agreement is not truth); could be softened to "likely widely believed". Non-blocking.
  - Not a regulated market (product/research), so R23 does not apply. No R24 promotion.
  - Suggested correction when convenient: set `risk_class` to `"A"` and drop the search-target domains (or mark them as search filters), so the record does not claim a sandbox/network justification it does not need.
