# Review checklist: `rtms`

- **Reviewer:** Darts AI first pass (awaiting named human sign-off)
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `92decd0c4cfae68da96a7a8d3713f252750f1ee8` (`partner-built/zoom-plugin/skills/rtms`)
- **Content SHA-256:** `685b0fe8ad36e30eba51f1dcb8fec494151138a2995774eeaf82500b10367576` (as scanned; see source.json for the hosted value)
- **Risk class:** A (instructions only)
- **AI-assisted first pass:** yes (opencode / SubQ Savant 1.4 Free)
- **Reviewer independence:** No stake in this skill; content was read as data. ☑

## Decision

**Prepared**

Reason: Instructions-only skill with no bundled code, no network use and no credential access. All files were read in full and no hard failure was found.

## Files read in full

`LICENSE`, `RUNBOOK.md`, `SKILL.md`, `concepts/connection-architecture.md`, `concepts/lifecycle-flow.md`, `examples/ai-integration.md`, `examples/manual-websocket.md`, `examples/rtms-bot.md`, `examples/sdk-quickstart.md`, `references/connection.md`, `references/data-types.md`, `references/environment-variables.md`, `references/media-types.md`, `references/quickstart.md`, `references/webhooks.md`, `troubleshooting/common-issues.md`

## Automated scan

Report: `reviews/rtms/2026-12-18-scan.json` - 16 files, suggested minimum class A, **0 hard failures**.

Domains seen:
  - `api.openai.com` (examples/ai-integration.md:233)
  - `api.zoom.us` (examples/rtms-bot.md:183)
  - `developers.zoom.us` (SKILL.md:47, SKILL.md:342, SKILL.md:343, SKILL.md:344, examples/rtms-bot.md:691)
  - `devforum.zoom.us` (SKILL.md:126, SKILL.md:345, troubleshooting/common-issues.md:396)
  - `github.com` (SKILL.md:50, SKILL.md:305, SKILL.md:306, SKILL.md:307, SKILL.md:308)
  - `marketplace.zoom.us` (SKILL.md:272, SKILL.md:292, references/quickstart.md:134, references/quickstart.md:155)
  - `www.apache.org` (LICENSE:4, LICENSE:196)
  - `zoom.github.io` (SKILL.md:48, SKILL.md:49)

Soft hits and their disposition:
  - R11 shell-pattern `examples/sdk-quickstart.md:9`: package install (check pinning): npm install @zoom/rtms express
  - R13 credential-path `examples/sdk-quickstart.md:15`: .env file: # .env
  - R13 credential-path `references/environment-variables.md:3`: .env file: ## Standard `.env` keys
  - R13 credential-path `references/quickstart.md:15`: .env file: # .env file
  - R11 shell-pattern `references/quickstart.md:28`: package install (check pinning): npm install
  - R11 shell-pattern `references/quickstart.md:96`: package install (check pinning): npm install @zoom/rtms express
  - R16 shell-pattern `troubleshooting/common-issues.md:266`: recursive delete: rm -rf node_modules package-lock.json
  - R11 shell-pattern `troubleshooting/common-issues.md:267`: package install (check pinning): npm install

Soft hits are all documentation snippets: `npm install` lines are examples a developer would run in their own project (the skill bundles no code and executes nothing), `.env` mentions document credential names without reading any file, and `rm -rf node_modules` is a troubleshooting snippet. Domains are documentation/reference links only - the skill itself contacts nothing.

## Capabilities declared

`executes_code: false`; filesystem read `working-folder`, write `none`; network `[]`; credentials `[]`; installs_packages `[]`; persistent_changes `false`; destructive_actions `[]`.

## Modifications

Yes - see `CHANGES.md`. Two links to `../../meeting-sdk/linux/meeting-sdk-bot.md` (outside this skill folder) were replaced with plain text in `examples/rtms-bot.md`.

## Re-grade, 2026-12-21

Re-graded under the 2026-12-21 rule (network through the agent's own tools): kept **Class A**. The matches are documentation or code examples for the user's own application, or local commands; the agent does not change remote state or use user credentials as part of the skill.
