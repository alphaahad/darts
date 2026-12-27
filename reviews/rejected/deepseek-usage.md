# deepseek-usage

- **Source:** `OpenMinis` (MIT) — see `reviews/deepseek-usage/2026-12-21-second-review.md`
- **Date:** 2026-12-27 (rejected following 2026-12-21 independent second review)
- **Decision:** Rejected.
- **Rule(s):** R11, R12, R13, R14
- **Reason:** Requires storing account password (`DEEPSEEK_EMAIL` + `DEEPSEEK_PASSWORD`), extracts `localStorage.getItem('userToken')` to call an undocumented private API, injects un-SRI'd third-party JS from `cdnjs.cloudflare.com` into an authenticated origin, and calls undeclared `memory_write` persistence. Also hard-codes `?month=5&year=2026`.
