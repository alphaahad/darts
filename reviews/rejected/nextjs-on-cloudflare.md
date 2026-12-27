# nextjs-on-cloudflare

- **Source:** `cloudflare/skills` (Apache-2.0) — see `reviews/nextjs-on-cloudflare/2026-12-27-second-review.md`
- **Date:** 2026-12-27 (rejected following independent second review)
- **Decision:** Rejected.
- **Rule(s):** R4, R11, R14
- **Reason:** Core mechanism runs unpinned `npx skills add cloudflare/vinext` (executing an unpinned npm package and installing unreviewed upstream skills from `main`) and instructs the agent to fetch and follow unpinned remote `main`-branch `SKILL.md` files from GitHub.
