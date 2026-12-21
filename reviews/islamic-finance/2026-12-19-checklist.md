# Review Checklist - `islamic-finance`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, opencode)
- **Risk class:** C
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/moshe-ship/hurmoz @ `e053ba8a324984b326710769151d4ae155e40041` (path `islamic-finance`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2026 Musa the Carpenter)
- **Files read:** LICENSE (21 lines), SKILL.md (84 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** instructions only - may contact api.gold-api.com for the gold price with the user's shell; no bundled code, no credentials, no installs, no persistent changes, no destructive actions.
- **Risk class rationale:** Class C: the zakat workflow runs `curl https://api.gold-api.com/price/XAU` to fetch the gold price (with a manual fallback). That is the only domain contacted.
- **Modifications:** none - copied verbatim.
- **Notes:** Regulated field (finance): the skill already says not to issue fatwas and to consult one's sharia adviser, and warns that the zakat calculation is approximate - the R23 boundary is present in its own words (Arabic). Frontmatter credits Mousa Abu Mazin; the licence holder is Musa the Carpenter.
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
