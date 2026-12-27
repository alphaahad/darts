# Changes by Darts

Original: https://github.com/moshe-ship/hurmoz/tree/e053ba8a324984b326710769151d4ae155e40041/saudi-pay (MIT, Copyright (c) 2026 Musa the Carpenter). Our changes are offered under the same licence. The author has not reviewed or endorsed them.

## 2026-12-21

File changed: `SKILL.md` (notice added after the frontmatter).

- **Confirm each payment request; test keys only.** Added a short Arabic and English rule: before any command that creates a payment, charge or checkout, show the gateway, amount, currency and key type and wait for the user's explicit approval of that request; use test keys only, stop if a key looks live, never use real card data. Why: SAFETY.md R21 (financial transactions need confirmation of each action).
- **One credential per gateway.** The PayTabs Profile ID moved from the `PAYTABS_PROFILE_ID` environment variable (frontmatter, setup and request) to a `YOUR_PROFILE_ID` placeholder in the request, like HyperPay's `YOUR_ENTITY_ID`. Why: SAFETY.md section 5 allows at most one user-supplied environment variable per declared service.

- 2026-12-27 (`SKILL.md`, `source.json`): Noted `curl` snippets are reference examples and should use stdin/config instead of inline secret headers; updated `executes_code` — SAFETY.md §5, §8 F
