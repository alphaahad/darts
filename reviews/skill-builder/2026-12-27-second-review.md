# Second review: `skill-builder`

- Reviewer: independent AI second review (`research` subagent, Chunk 8, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `skill-builder`
- **risk_class_declared / risk_class_recommended:** `C` / `C`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (11 lines), `LICENSE` (21 lines), `SKILL.md` (94 lines), `source.json` (70 lines)
- **blockers:**
  - `SKILL.md:17,87` (`R11`): Gives unpinned `pip install "skill-seekers[mcp]"` and `pip install skill-seekers` commands. Fix: pin exact versions (even for user-run setup).
  - `SKILL.md:75-76` (`R14` / `R16` / `R21` / §5): Lists `upload_skill` ("Upload to platform API") and `install_skill` ("End-to-end install workflow") without requiring explicit user confirmation before uploading data externally or installing into agent directories, and without declaring them in `source.json` `destructive_actions` / `persistent_changes`. Fix: gate both behind explicit confirmation (or exclude them from workflow) and declare appropriately.
  - `source.json:54` (§5): Declares `network: []`, yet CLI fallback `skill-seekers create <source>` (`SKILL.md:90`) and MCP scraping tools (`scrape_docs`, `scrape_github`, `scrape_video`) fetch arbitrary user-supplied URLs/repos/videos over the network. Fix: clarify/restrict allowed network behavior and update `source.json` accordingly (open-ended scraping exceeds strict Class C fixed-domain rules).
- **notes:** Darts' modification (`SKILL.md:13`) properly forbids the agent from installing packages or modifying MCP config on its own. `source.json` omits `review.reviewers`.
- **summary:** Useful Skill Seekers wrapper with a good user-setup guardrail, but blocked by unpinned pip instructions (`R11`), ungated `upload_skill`/`install_skill` tools (`R14`/`R16`/`R21`), and undeclared open-ended network scraping (§5).
