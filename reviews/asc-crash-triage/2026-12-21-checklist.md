# Review checklist: `asc-crash-triage`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/rorkai/app-store-connect-cli-skills @ `6b09259f4a9dd976fbde810c83c71eec50cf0912` (path `skills/asc-crash-triage`)
- **Content SHA-256 (as downloaded):** `20807763408ea8fcc7290253c5f6606d2b348b6b18f4c96b8ff568bbc37c0a2a`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 77 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: none.

No scanner findings. Instructions only; every command is a read (`asc ... list`, `view`, `info`, `performance download` to a local file). Class C because the skill's core action drives the `asc` CLI, which calls the App Store Connect API (`api.appstoreconnect.apple.com`) - the one service needed for the stated purpose. The user's App Store Connect API key is configured in the `asc` CLI by the user and is not read by the skill, so `credentials` is empty; `ASC_APP_ID` is an app identifier, not a secret. No mutations, installs or hidden content. Credit: upstream owner is the Rork organisation; the LICENSE names Rudrank Riyam as copyright holder.

## Capabilities

Drives the user's `asc` CLI for read-only App Store Connect queries; may save `metrics.json` in the working folder; declared domain `api.appstoreconnect.apple.com`; no bundled code, no credentials read by the skill, no installs, no destructive actions.

## Modifications

None - copied verbatim.

Sandbox: pending (sign-off prep). Second review: pending.
