# Second review: `requesthunt`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `requesthunt`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `source.json` (76), `LICENSE` (176), `CHANGES.md` (11), `SKILL.md` (211), `.claude-plugin/plugin.json` (24), `examples/calendar-app-research.md` (299), `examples/scheduling-tools-research-report.md` (266). (No bundled code files.)
- **blockers:** none
- **notes:**
  - **CREDITS.md** discrepancy: `.claude-plugin/plugin.json:10` says `"license": "MIT"` and line 22 references `"commands": ["./scripts/"]` (non-existent), while root `LICENSE` and `source.json:36` are `Apache-2.0`.
  - `SKILL.md:35` says "Use environment variables or the secured config file", slightly contradicting line 31 ("do not write it to a config file").
  - `SKILL.md:100-118,207-209`: `scrape start` and `search --expand` consume paid API credits; consider adding an explicit user-confirmation step before broad scrapes.
  - `SKILL.md:211` lists `Agent Setup: https://requesthunt.com/setup.md` as an informational URL (does not instruct the agent to fetch/obey it; `R4` OK).
  - Strong `Content Safety` section (`SKILL.md:160-168`) treating scraped content as untrusted input; `curl | sh` and `config set-key` already removed (`CHANGES.md` and Apache-2.0 notice present).
- **summary:** Clean, well-guarded Class C skill after Darts's earlier `R11`/`R13` fixes, with explicit untrusted-data handling. Only minor plugin-metadata, wording, and credit-confirmation notes remain.
