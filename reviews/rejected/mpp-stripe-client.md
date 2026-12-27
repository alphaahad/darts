# mpp-stripe-client

- **Source:** [openlinksoftware/ai-agent-skills](https://github.com/openlinksoftware/ai-agent-skills/tree/8e94fc63666585265b9a5558f08049fbcabe7387/mpp-stripe-client) (MIT)
- **Date:** 2026-12-27 (rejected following 2026-12-21 independent second review)
- **Decision:** Rejected.
- **Rule(s):** R11, R13, R18, R21
- **Reason:** Independent second review (`reviews/mpp-stripe-client/2026-12-21-second-review.md`) found unbundled code executed from a hardcoded author-machine path (`~/Documents/Management/Development/mpp-stripe-client/`), unpinned `npm install`/`npx tsx`, undeclared network targets (`SERVER_URL`, `registry.npmjs.org`, `MPPX_STRIPE_SPT_URL`), inline `STRIPE_SECRET_KEY` on the CLI, and automatic payment/token creation without explicit per-action confirmation.
