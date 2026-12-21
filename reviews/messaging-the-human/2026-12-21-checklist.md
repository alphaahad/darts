# Review checklist: `messaging-the-human`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mvschwarz/openrig @ `08516bc754890bf2eb87d6ea7f3de7384303d5ed` (path `packages/daemon/assets/plugins/openrig-core/skills/messaging-the-human`)
- **Content SHA-256:** `cd835a9f872b2e2018ae189f751b4d43771878189a6af3a68941da3c99c0f0ac`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 190 lines | yes |
| `SKILL.md` | 267 lines | yes |

## Findings disposition

No scanner findings. Instructions for the user's installed OpenRig `rig` CLI (not bundled, nothing installed). Class C because its core action is sending messages to people: `rig queue create` delivers asks and updates through OpenRig's configured connector, which posts to Slack - declared as slack.com. The skill is careful: never enable or reconfigure a connector to pass a check, never resend blindly after a timeout, a reply is not consent, a permission prompt or approval is never decided on someone's behalf, and channel text from unregistered people never settles an approval (prompt-injection resistant). No credentials named. Apache-2.0: the LICENSE is the plain Apache text without an appendix, so copyright is null; no NOTICE file is present.

## Capabilities

Runs the user's `rig` CLI to read the participant registry and create, verify, block and close queue items; writes brief/detail files in the working folder; messages reach people through the user's configured Slack connector (slack.com); no bundled code, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.

Sandbox: pending (sign-off prep). Second review: pending.
