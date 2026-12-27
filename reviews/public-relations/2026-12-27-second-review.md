# Second review: `public-relations`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `public-relations`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `source.json` (76), `LICENSE` (21), `SKILL.md` (162), `evals/evals.json` (67), `references/crisis-communications.md` (113), `references/journalist-pitching.md` (368), `references/media-outlets.md` (207), `references/newsjacking.md` (220), `references/podcast-guest-prep.md` (60), `references/press-platforms.md` (188), `references/press-releases.md` (186), `references/statement-templates.md` (145), `references/story-angles.md` (87). (No code files.)
- **blockers:** none
- **notes:**
  - `references/newsjacking.md:147` mentions `brew install jq` in prose (unpinned user setup hint; `installs_packages: []`).
  - `SKILL.md:141`, `references/journalist-pitching.md:329`, `references/newsjacking.md:176` reference optional external tool `dev-browser` (not declared).
  - `references/newsjacking.md:153-171` uses `curl -s` with `QUERY`/`SUBREDDIT` placeholders; advise URL-encoding/validating user inputs before shell substitution.
  - `references/press-releases.md:103` mentions a "pay-per-call wire API" option for an "agent running the launch end to end with no human checkout" in a comparison table (informational; does not instruct auto-publishing without confirmation, though `R21` requires confirmation for any send/publish/spend).
- **summary:** Clean earned-media playbook with explicit untrusted-data prompt-injection guidance (`newsjacking.md:5`) and proper legal-counsel escalation for Tier 4 crises (`crisis-communications.md:33-37`). HTTPS-only `curl` domains match `capabilities.network`.
