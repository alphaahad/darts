# Review checklist: `name-what-im-feeling`

- **Reviewer:** Darts AI first pass (awaiting named human sign-off)
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (`skills/name-what-im-feeling`)
- **Content SHA-256:** `c8ae428dd65a377c61a2e7837fc1a2ce92de3e69df9514a790af28bedfd334cd` (as scanned; see source.json for the hosted value)
- **Risk class:** A (instructions only)
- **AI-assisted first pass:** yes (opencode / SubQ Savant 1.4 Free)
- **Reviewer independence:** No stake in this skill; content was read as data. ☑

## Decision

**Prepared**

Reason: Instructions-only skill with no bundled code, no network use and no credential access. All files were read in full and no hard failure was found.

## Files read in full

`LICENSE`, `SKILL.md`

## Automated scan

Report: `reviews/name-what-im-feeling/2026-12-18-scan.json` - 2 files, suggested minimum class A, **0 hard failures**.

Domains seen:
  - `mohitagw15856.github.io` (SKILL.md:68)

Soft hits and their disposition:
  - none

It explicitly locates an emotion without diagnosing and points to professional support for heavy or persistent states (R23 boundary satisfied for this wellbeing tool).

## Capabilities declared

`executes_code: false`; filesystem read `working-folder`, write `none`; network `[]`; credentials `[]`; installs_packages `[]`; persistent_changes `false`; destructive_actions `[]`.

## Modifications

None - copied verbatim from upstream.
