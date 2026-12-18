# Review checklist: `youtube-script-writer`

- **Reviewer:** Darts AI first pass (awaiting named human sign-off)
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (`skills/youtube-script-writer`)
- **Content SHA-256:** `a17b9fcf424e01f65049b4f390175245a3a73f5313b14e579d70606305fe7889` (as scanned; see source.json for the hosted value)
- **Risk class:** A (instructions only)
- **AI-assisted first pass:** yes (opencode / SubQ Savant 1.4 Free)
- **Reviewer independence:** No stake in this skill; content was read as data. ☑

## Decision

**Prepared**

Reason: Instructions-only skill with no bundled code, no network use and no credential access. All files were read in full and no hard failure was found.

## Files read in full

`LICENSE`, `SKILL.md`

## Automated scan

Report: `reviews/youtube-script-writer/2026-12-18-scan.json` - 2 files, suggested minimum class A, **0 hard failures**.

Domains seen:
  - `mohitagw15856.github.io` (SKILL.md:123)
  - `www.youtube.com` (SKILL.md:119)

Soft hits and their disposition:
  - R11 shell-pattern `SKILL.md:121`: npx runs a package from the registry: Install only this skill: `npx pm-claude-skills add --skills youtube-script-writer`

The scanner's R11 hit on the `npx` line is resolved by the removal. The remaining `youtube.com` and `mohitagw15856.github.io` links are prose references, not commands.

## Capabilities declared

`executes_code: false`; filesystem read `working-folder`, write `none`; network `[]`; credentials `[]`; installs_packages `[]`; persistent_changes `false`; destructive_actions `[]`.

## Modifications

Yes - see `CHANGES.md`. Removed the unpinned install line `npx pm-claude-skills add --skills youtube-script-writer`.
