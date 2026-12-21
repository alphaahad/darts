# Review checklist: `testimonial-collector`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/brianrwagner/ai-marketing-skills @ `4925f84454348cb756d979d30239b0db967d239c` (path `testimonial-collector`)
- **Content SHA-256 (as downloaded):** `379f1c37b1785105bf2dcdc9d479cc330ed47c726dd5a162e6557ee551218194`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 213 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: none.

No scanner findings. Instructions only. The draft-on-behalf method writes a testimonial in the client's voice, but only for the client to approve or edit, and the required self-critique includes an ethics check for claims the client did not make or numbers the agent added - so it does not fabricate endorsements. Cross-references the author's `case-study-builder` (already hosted) by name. The closing “Skill by Brian Wagner” line is attribution in the skill file, not inserted into output. No commands, network, credentials or hidden content.

## Capabilities

Instructions only - works from the user's client details and messages; no bundled code, no file writes, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
