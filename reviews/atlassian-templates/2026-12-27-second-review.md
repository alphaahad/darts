# Second review: `atlassian-templates`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `atlassian-templates`
- **risk_class_declared:** C | **risk_class_recommended:** C (agree — uses Atlassian MCP server to create/update pages and create Jira issues per 2026-12-21 rule)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (233), `source.json` (76), `references/governance-framework.md` (234), `references/template-design-patterns.md` (252), `scripts/template_scaffolder.py` (418)
- **blockers:**
  1. `SKILL.md:21,162-174,180-193` (`R16`/`R21`) — instructs calling `mcp__atlassian__createConfluencePage`, `mcp__atlassian__updateConfluencePage` (including multi-space batch deploys and page reverts), and `mcp__atlassian__createJiraIssue` without requiring explicit user confirmation first. `source.json:59` asserts *"(after user confirms)"*, which `SKILL.md` never enforces. **Fix:** add an explicit user-confirmation step in `SKILL.md` before every create, update, batch deploy, or revert MCP call.
  2. `source.json:58-60` (`SAFETY.md` §5) — `capabilities.destructive_actions` mentions Jira/Confluence pages only; update to explicitly include creating Jira issues (`createJiraIssue`) and reverting Confluence pages.
- **notes:**
  - `scripts/template_scaffolder.py:31-58,76-96,260-287` interpolates `--sections` and helper arguments (`text`, `color`, `content`, `title`, `jql`, `h`, `cell`) into XHTML/Confluence storage format without `html.escape()`, risking malformed XHTML or XML/macro injection if fed untrusted text.
  - `template_scaffolder.py` does no file I/O (stdout only), so `source.json:49-50` (`working-folder`) is over-declared.
  - `SKILL.md:156` references unbundled `project-management/references/atlassian-mcp-tools.md` and `.mcp.json`.
  - `template_scaffolder.py:67-68` lists `expand` and `jira-issues` in `MACRO_MAP`, but `build_custom_template` (lines 268-285) ignores them.
- **summary:** Useful Confluence/Jira template scaffolder (418 LOC clean stdlib Python), but `SKILL.md` lacks explicit user-confirmation gates before MCP write/update/revert actions (`R16`/`R21`) and `template_scaffolder.py` should XML-escape interpolated values.
