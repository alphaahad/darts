# Review checklist: `cold-outreach-sequence`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/brianrwagner/ai-marketing-skills @ `4925f84454348cb756d979d30239b0db967d239c` (path `cold-outreach-sequence`)
- **Content SHA-256:** `36bd9eefee8e63db8daee7250b0761c66515d54768060e8e3c40194a57434b59`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 241 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

No scanner findings. Instructions only: message formulas, templates and a self-critique pass. It tells the agent to use its own web search for public news about the prospect before writing; that is the host's search tool on public information about a business contact, no endpoint of the skill's own, so network is declared empty (same as the approved sibling `case-study-builder`). It only drafts messages - nothing is sent on the user's behalf (R21 not engaged). The closing line `*Skill by Brian Wagner | AI Marketing Architect | brianrwagner.com*` is an author credit inside the skill file, not an instruction to add promotion to the user's output (R24 not engaged); kept, as in the sibling.

## Capabilities

Instructions only - may use the host's web search for public prospect research; drafts text in the conversation; no bundled code, no network endpoint of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
