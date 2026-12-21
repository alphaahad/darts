# Review checklist: `oauth`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/oauth`)
- **Content SHA-256:** `cb92edd70df3520e810397eb03ecd7c6a3794f85d5d0ce9bbd040ac87787f843` (of the prepared folder; the scan copy in this folder holds the intake hash when they differ)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read: concepts/oauth-flows.md, concepts/pkce.md, concepts/scopes-architecture.md, concepts/state-parameter.md, concepts/token-lifecycle.md, examples/device-flow.md, examples/pkce-implementation.md, examples/s2s-oauth-basic.md, examples/s2s-oauth-redis.md, examples/token-refresh.md, examples/user-oauth-basic.md, examples/user-oauth-mysql.md, LICENSE, references/classic-scopes.md, references/environment-variables.md, references/granular-scopes.md, references/oauth-errors.md, RUNBOOK.md, SKILL.md, troubleshooting/common-errors.md, troubleshooting/redirect-uri-issues.md, troubleshooting/scope-issues.md, troubleshooting/token-issues.md

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: R13 (.env mentions, Keychain lines in a Swift sample), R15 (`sudo ntpdate` clock-sync example), R11 (`npm install` in the Redis example) - all accepted as documentation examples: the skill executes nothing, reads no credentials and bundles no code; the commands are for the user's own app and infrastructure.

## Capabilities

None beyond reading the working folder.

## Modifications

None - copied verbatim (no outside-folder links and no promotional line).

## Notes

All 23 files reviewed. The two scope references (classic-scopes.md, 4,498 lines; granular-scopes.md, 2,964 lines) are generated Zoom scope tables; the whole files were checked line-by-line for structure and anomalies (every line classified; only expected headings, scope tables, API links and descriptions; no hidden Unicode, no instructions, no code beyond scope names). The only oddity is mojibake apostrophes in a few classic scope descriptions. All other files read in full. Domains (zoom.us, api.zoom.us, developers.zoom.us, marketplace.zoom.us, datatracker.ietf.org, github.com, example.com and scope-reference links) are documentation, endpoints the user's app calls, or RFC references; the skill itself contacts nothing.

## Re-grade, 2026-12-21

Re-graded under the 2026-12-21 rule (network through the agent's own tools): kept **Class A**. The matches are documentation or code examples for the user's own application, or local commands; the agent does not change remote state or use user credentials as part of the skill.
