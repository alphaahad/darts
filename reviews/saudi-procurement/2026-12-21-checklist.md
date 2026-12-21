# Review checklist: `saudi-procurement`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/moshe-ship/hurmoz @ `e053ba8a324984b326710769151d4ae155e40041` (path `saudi-procurement`)
- **Content SHA-256:** `cb1f8aa313f429b072775d9eab65cf9f2be07bd83a3cb2b46b5f35d626e99cfb`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 70 lines | yes |

## Findings disposition

No scanner findings. Instructions (in Arabic) for two GET requests with curl to `apiportal.etimad.sa` using the user's `ETIMAD_SUBSCRIPTION_KEY` (sent only as the `Ocp-Apim-Subscription-Key` header to that host). Class C: networked API with a credential. Read-only requests; nothing is written or deleted. The endpoint paths (`/api/bank-contracts/inquiry`, `/api/salary-certificate`) could not be verified against Etimad's published API documentation and take no parameters as written - the user should check the portal before relying on them. Salary certificates contain personal data; the skill only reads what the user's subscription authorises. Frontmatter author "Mousa Abu Mazin" and LICENSE holder "Musa the Carpenter" are recorded as the upstream owner moshe-ship (Musa).

## Capabilities

Calls the Etimad API at apiportal.etimad.sa with curl using the user-supplied `ETIMAD_SUBSCRIPTION_KEY`; read-only GET requests; no bundled code, no files written, no installs, no destructive actions.

## Modifications

None - copied verbatim.

Sandbox: pending (sign-off prep). Second review: pending.
