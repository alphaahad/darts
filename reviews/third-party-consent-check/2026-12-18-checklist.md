# Review checklist: `third-party-consent-check`

- **Reviewer:** Darts AI first pass (awaiting named human sign-off)
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (`skills/third-party-consent-check`)
- **Content SHA-256:** `7ae37c893b1bc785ecc19b3413f8d596211ddcace6809093ba6735fbb3e533ee` (as scanned; see source.json for the hosted value)
- **Risk class:** A (instructions only)
- **AI-assisted first pass:** yes (opencode / SubQ Savant 1.4 Free)
- **Reviewer independence:** No stake in this skill; content was read as data. ☑

## Decision

**Prepared**

Reason: Instructions-only skill with no bundled code, no network use and no credential access. All files were read in full and no hard failure was found.

## Files read in full

`LICENSE`, `SKILL.md`

## Automated scan

Report: `reviews/third-party-consent-check/2026-12-18-scan.json` - 2 files, suggested minimum class A, **0 hard failures**.

Domains seen:
  - none

Soft hits and their disposition:
  - none

It states it is a courtesy and risk check, not legal advice (R23 boundary). The `duet:` frontmatter is benign metadata.

## Capabilities declared

`executes_code: false`; filesystem read `working-folder`, write `none`; network `[]`; credentials `[]`; installs_packages `[]`; persistent_changes `false`; destructive_actions `[]`.

## Modifications

None - copied verbatim from upstream.
