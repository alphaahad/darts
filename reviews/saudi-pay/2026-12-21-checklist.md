# Review Checklist - `saudi-pay`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** C
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/moshe-ship/hurmoz @ `e053ba8a324984b326710769151d4ae155e40041` (path `saudi-pay`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2026 Musa the Carpenter)
- **Content SHA-256 (upstream, from scan):** `72d4b188de1af4af644d70476dbda824df72b2c03db2d480b8af05b84cf13a26`
- **Files read:** CHANGES.md (10 lines), LICENSE (21 lines), SKILL.md (292 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read="none", write="none"; network=["api.moyasar.com", "api.tap.company", "eu-test.oppwa.com", "secure.paytabs.sa", "api.tabby.sa", "api.tamara.co"]; credentials=["MOYASAR_API_KEY", "TAP_SECRET_KEY", "HYPERPAY_TOKEN", "PAYTABS_SERVER_KEY", "TABBY_API_KEY", "TAMARA_TOKEN"]; installs_packages=[]; persistent_changes=false; destructive_actions=["create a payment, charge or checkout session on a gateway (test keys only; explicit user approval of each request)"]
- **Modifications:** see CHANGES.md; notice added at the top of each changed file.
- **Notes:** Class C: curl calls to six gateway APIs with one user-supplied key per gateway. Modified: added an Arabic+English rule to confirm each payment/charge/checkout request and use test keys only (R21), and replaced the PayTabs Profile ID env var with a request placeholder so there is one credential per service. Fee table may be out of date. Developer integration guide, not financial advice; role engineering/backend (not a regulated finance role).
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Rescan:** Post-fix rescan of skills/saudi-pay: 0 hits, 0 hard.
