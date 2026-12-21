# Review checklist: `mpp-stripe-client`

- **Skill:** MPP Stripe Client (`mpp-stripe-client`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/openlinksoftware/ai-agent-skills @ `8e94fc63666585265b9a5558f08049fbcabe7387` (path `mpp-stripe-client`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 OpenLink Software
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1074 B), SKILL.md (3162 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/mpp-stripe-client/2026-12-19-scan.json` - 0 hard failures. R11 hits (lines 27, 57, 60: `npm install`, `npx tsx`) and an R14 false positive (line 40 is a pre-build reminder). The line-60 R13 `.env` hit is a warning *not* to use `.env`; the key is read from the user-supplied `STRIPE_SECRET_KEY` env var and never written by the skill. Domains in text: none.
- **Category (final):** primary `engineering/fullstack`, also `engineering/backend`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": ["~/Documents/Management/Development/mpp-stripe-client"], "write": "none"}, "network": ["stripe.com"], "credentials": ["STRIPE_SECRET_KEY"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Runs a Stripe MPP client that retries a paid resource after a 402 challenge, using a Stripe *test* secret key the user provides. It operates on a project the author assumes at `~/Documents/Management/Development/mpp-stripe-client/` (outside the working folder - declared), installs its dependencies there, and creates test payment objects. The user must supply URL and key before anything runs; no real charge is made with a test key.
- **Network and URLs:** stripe.com (Stripe API, test mode) plus the user-supplied target URL; the skill names no other service.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
