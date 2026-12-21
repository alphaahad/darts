# Review checklist: `voice-ai-integration`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/abcnuts/manus-skills @ `48c760280dab4df57951e31057720926b271f530` (path `skills/integration-skills/voice-ai-integration`)
- **Content SHA-256 (as downloaded):** `b743cb23c73ce29a47e802341ebe74e2722663b32a7b71685c8039b21573c33d`
- **Risk class:** C
- **Verdict:** **Dropped** - no licence text

## Files read

| File | Size | Read in full |
|---|---|---|
| `SKILL.md` | 450 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: R11 x2; domains seen: dev.hume.ai, orm.drizzle.team, trpc.io, www.twilio.com.

No licence file: the skill folder and the downloaded repository root have no LICENSE (same repository as the dropped `app-store-submission-packager` in cluster 14). The SKILL.md frontmatter says `license: MIT`, but there is no licence text and no copyright holder, so the MIT condition of keeping the notice cannot be met and the grant is unclear (CREDITS.md §2: link only). The content is also written for the Manus platform (`webdev_request_secrets`) and the repository looks like a collection of platform skills, so authorship is not established (R22). Content was read in full: a Hume EVI + Twilio + tRPC voice-training app guide (would have been Class C with several API credentials; it also put a Hume API key in a WebSocket URL). No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
