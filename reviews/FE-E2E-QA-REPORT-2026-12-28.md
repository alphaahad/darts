# Darts — Frontend-Only E2E QA Report (2026-12-28)

- **Scope:** Strictly frontend (`site/src/`, `scripts/build_site.py`, `site/dist/`, production `vercel.json` CSP headers). Zero skill files, safety/credits policies, signing keys, or `scan-full.yml` were modified.
- **Method:** Two-wave audit — Wave 1 deterministic static sweeps across all `3,030` built HTML files, followed by Wave 2 real headless Chrome CDP auditing across `27` page families × `4` viewports (`1440×900`, `768×1024`, `390×844`, `360×800` — `84` page×viewport renders) under exact production `vercel.json` `Content-Security-Policy` headers, plus interactive flow tests and visual screenshot inspection.
- **Final Verdict:** **84 / 84** real-browser page×viewport checks clean (**`0` console/CSP errors**, **`0` broken links/anchors**, **`0` horizontal overflow**, **`0` sub-44px mobile tap targets**), **105 / 105** unit tests passing (including 4 new FE regression guards in `tests/test_fe_sanity.py`).

---

## Defects Found & Fixed

| # | Area | Defect Found (Root Cause) | Fix Applied | Verification |
|---|---|---|---|---|
| 1 | `/stats/` CSS caching | `vercel.json` serves `/assets/*` with `max-age=86400`; unversioned asset links served stale CSS/JS after deploys, leaving `/stats/` unstyled. | Added SHA-256 content-hash `_asset_version()` across all files in `site/src/assets/` and appended `?v=$asset_v` to `site.css`, `site.js`, `search.js`, `stats.js`, `footer-dots.js`, `intro.js`, `hero-mural.jpg`, and `favicon.svg`. | Verified `?v=` in built HTML + live `HTTP 200` + `test_fe_sanity.py`. |
| 2 | `/stats/` CSP violation | `stats.js` wrote inline `style="width:..."` / `style="height:..."` strings inside `innerHTML`, triggering 4 CSP `style-src 'self'` errors per render and zeroing out chart/funnel bars. | Rebuilt `stats.js` with inline `<svg>` bar chart geometry attributes and semantic `<progress>` bars (zero inline `style=` anywhere). | Verified `0` console/CSP errors locally and live + `test_fe_sanity.py`. |
| 3 | `/stats/` layout | Cramped `48rem` `.prose-page` column crushed KPI tiles, funnels, and top lists into narrow orphan rows. | Upgraded to full-width `82rem` `.stats-page` Swiss Atelier grid (6-col KPIs desktop / 2×3 mobile, SVG chart, 3-col funnels & top lists, split Registry/Markets/Review). | Visually verified desktop (`1440×900`) and mobile (`390×844`) live on `darts.surf/stats/`. |
| 4 | `<pre><code>` blocks | Zero `pre` CSS existed in `site.css`; inline `code` padding rendered jagged stripe highlights and long lines bled off-screen (`right: 965px` on `390px` mobile across `/clients/*`, `/developers/`, `/about/`). | Added dark Swiss Atelier `pre` code slab (`overflow-x: auto`, `max-width: 100%`, clean `pre code` reset) in `site/src/assets/site.css`. | Wave 2 re-audit: `badPre` dropped from `11` instances to `0`; verified on `client_cursor_mobile.png` and `developers_desktop.png`. |
| 5 | Code copy UX & fallback | Code blocks on `/clients/*`, `/developers/`, and `/about/` lacked copy buttons; `site.js` ignored rejected `navigator.clipboard.writeText` promises instead of falling back. | Added `fallbackCopy()` fallback and auto-wired `44px` `.pre-copy` buttons onto every `<pre>` block in `site/src/assets/site.js` (also wired to cookieless `click_copy` / `click_copy_mcp` telemetry). | Verified in browser (`client_cursor_mobile.png`, `developers_desktop.png`) with `0` CSP errors. |
| 6 | Skill page URL overflow | `.skill-grid` lacked `min-width: 0` on children and `overflow-wrap: anywhere` on `.prose`/`.changes` links, causing long URLs on `/skills/pdf/` and `/skills/docx/` to overflow to `804px` on mobile/tablet. | Added `.skill-grid > *, .listing > * { min-width: 0; }`, `minmax(0, 1fr)` mobile grid track, and `overflow-wrap: anywhere` on prose/changes/filelist links. | Wave 2 re-audit: `0` overflowing elements on `/skills/pdf/`, `/skills/docx/`, and all 84 renders. |
| 7 | Mobile tap targets | `Clear filters` (`34px`) and `.copy` (`36px`) fell below WCAG 2.2 AA `44px` minimum target height. | Upgraded `.copy`, `[data-clear]`, `.facets button`, `.facets summary`, and `.range-btn` to `min-height: 2.75rem` (`44px`). | Wave 2 re-audit: `smallTargets` dropped from `11` instances to `0`. |
| 8 | Navigation drawer a11y | Drawer lacked body scroll lock, keyboard `Tab`/`Shift+Tab` focus trap, and close-timer cancellation on rapid toggles. | Added `body.drawer-open { overflow: hidden; }`, focus trap in `site.js`, and `clearTimeout(drawerTimer)`. | Verified open/Escape close/focus restore in browser. |
| 9 | Discovery navigation | `/kits/` was missing from the main nav drawer; Kits, Client Setup, Proof Sheet, and Stats were missing from the footer. | Added `Curated Kits` to the nav drawer (`scripts/build_site.py`) and `Kits`, `Client Setup`, `Proof Sheet`, `Stats` to the footer (`base.html`). | Verified `14` nav drawer links and updated footer links. |
| 10 | Policy packs visual hierarchy | `/policy/` rendered packs as plain floating paragraphs with raw code links. | Wrapped packs in bordered `.pack-card` containers with crisp `Download JSON ->` buttons. | Visually verified on `policy_desktop.png`. |
| 11 | Copy consistency | `home.html` marquee still read `Zero Tracking`; `/proof/` sandbox breakdown omitted `33 unrecorded` (`248 + 213 != 494`); `/stats/` had stale `"not tracked"` / `"once storage is connected"` copy. | Updated `home.html` marquee to `No Cookies`, aligned `/proof/` & `/stats/` sandbox counts to `248 clean, 213 flagged, 33 unrecorded`, and synced `/stats/` tracking copy. | Verified via `test_fe_sanity.py` (`0` stale copy hits) and `proof_desktop.png`. |

---

## Domain Summary (FE E2E Plan A–J)

- **A. CSP & Console:** `PASS` (`0` console errors, `0` uncaught exceptions, `0` inline `style=`/`on*=` across all `3,030` built HTML files).
- **B. Caching & Fonts:** `FIXED → PASS` (all assets hashed in `_asset_version()` and versioned with `?v=`; self-hosted WOFF2 fonts verified loaded).
- **C. Interactive Flows:** `FIXED → PASS` (search, XSS escaping, Escape reset, all 4 quick chips returning `5`–`214` results, market facets `1080 → 29 → 1080`, copy + fallback, drawer focus trap & scroll lock, `/stats/` 7d/30d toggle).
- **D. Page-by-Page Visuals:** `FIXED → PASS` (inspected desktop + mobile screenshots across Home, Proof, Stats, Policy, Developers, Clients, Cursor, Kits, Teacher Week, For Teachers, Skills A/B/C/Modified, Markets, 404).
- **E. Responsive Matrix:** `FIXED → PASS` (`84/84` clean across `1440px`, `768px`, `390px`, `360px`; `0` overflow, `0` header overlap, `0` sub-44px tap targets).
- **F. Design System & Copy:** `FIXED → PASS` (`0` mojibake, `0` stale privacy claims, cohesive Swiss Atelier code blocks and policy cards).
- **G. Links & Meta:** `PASS` (`0` broken internal links/anchors, `0` external links missing `noopener`, `0` missing/duplicate `<h1>`).
- **H. Accessibility:** `FIXED → PASS` (`44px` targets, drawer focus trap, heading hierarchy `0` skips, semantic `<progress>` & SVG `role="img"`).
- **I. Privacy & Beacons:** `PASS` (`0` cookies, `0` external requests, `95` beacons captured locally with `beacons_have_raw_query: false`).
- **J. Regression Guards:** `FIXED → PASS` (`tests/test_fe_sanity.py` added; `105/105` unit tests OK).
