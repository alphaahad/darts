# Review checklist: `windows`

- **Reviewer:** Darts AI first pass (awaiting named human sign-off)
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `92decd0c4cfae68da96a7a8d3713f252750f1ee8` (`partner-built/zoom-plugin/skills/video-sdk/windows`)
- **Content SHA-256:** `ec5f9dfa33c3496bd98362944363b2f6fb3ceb07ba3318ac52b6a99b8c4321d7` (as scanned; see source.json for the hosted value)
- **Risk class:** A (instructions only)
- **AI-assisted first pass:** yes (opencode / SubQ Savant 1.4 Free)
- **Reviewer independence:** No stake in this skill; content was read as data. ☑

## Decision

**Prepared**

Reason: Instructions-only skill with no bundled code, no network use and no credential access. All files were read in full and no hard failure was found.

## Files read in full

`LICENSE`, `RUNBOOK.md`, `SKILL.md`, `concepts/canvas-vs-raw-data.md`, `concepts/sdk-architecture-pattern.md`, `concepts/singleton-hierarchy.md`, `examples/cloud-recording.md`, `examples/command-channel.md`, `examples/dotnet-winforms/README.md`, `examples/raw-audio-capture.md`, `examples/raw-video-capture.md`, `examples/screen-share-subscription.md`, `examples/send-raw-audio.md`, `examples/send-raw-video.md`, `examples/session-join-pattern.md`, `examples/transcription.md`, `examples/video-rendering.md`, `references/delegate-methods.md`, `references/samples.md`, `references/windows-reference.md`, `troubleshooting/build-errors.md`, `troubleshooting/common-issues.md`, `troubleshooting/windows-message-loop.md`, `windows.md`

## Automated scan

Report: `reviews/windows/2026-12-18-scan.json` - 24 files, suggested minimum class A, **0 hard failures**.

Domains seen:
  - `developers.zoom.us` (RUNBOOK.md:58, SKILL.md:17, SKILL.md:750, references/samples.md:276, references/windows-reference.md:1217)
  - `devforum.zoom.us` (SKILL.md:752, references/samples.md:278, references/windows-reference.md:1220)
  - `github.com` (SKILL.md:19, SKILL.md:169, SKILL.md:753, examples/cloud-recording.md:5, examples/command-channel.md:5)
  - `marketplacefront.zoom.us` (RUNBOOK.md:59, SKILL.md:18, SKILL.md:751, references/samples.md:277, references/windows-reference.md:3)
  - `www.apache.org` (LICENSE:4, LICENSE:196)
  - `zoom.us` (SKILL.md:104, concepts/sdk-architecture-pattern.md:120, examples/session-join-pattern.md:237, references/samples.md:54, references/samples.md:193)

Soft hits and their disposition:
  - none

Domains are documentation/reference links only (developers.zoom.us, marketplacefront.zoom.us, github.com, devforum.zoom.us). The `C:\tempsdk\...` paths are the author's local sample locations mentioned in prose; they are not links and the skill does not read them.

## Capabilities declared

`executes_code: false`; filesystem read `working-folder`, write `none`; network `[]`; credentials `[]`; installs_packages `[]`; persistent_changes `false`; destructive_actions `[]`.

## Modifications

None - copied verbatim from upstream.
