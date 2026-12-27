# Second review: `prospecting`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `prospecting`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `evals/evals.json` (282), `LICENSE` (21), `references/account-research.md` (59), `references/b2b-prospecting.md` (106), `references/compliance.md` (163), `references/data-sources.md` (301), `references/demand-signals.md` (131), `references/enrichment-playbook.md` (61), `references/list-sizing-and-refill.md` (91), `references/local-prospecting.md` (165), `references/saas-prospecting.md` (123), `references/signal-plays.md` (224), `references/signal-testing.md` (93), `references/sourcing-and-enrichment.md` (122), `SKILL.md` (289), `source.json` (72)
- **blockers:**
  - `references/demand-signals.md:123` (`R9`): Relative link `[creative-review-page.md](../../ad-creative/references/creative-review-page.md)` points outside the skill folder. **Fix:** Convert to plain text pointing to the upstream repo.
  - `SKILL.md:76`, `references/sourcing-and-enrichment.md:79-86` + `source.json:58-60` (`R21`): `source.json` declares `destructive_actions: ["...spending credits and revealing business contact data (confirm the cost estimate first)"]`, yet `SKILL.md` does not explicitly instruct the agent to **stop and obtain explicit user confirmation** after estimating credits before calling paid enrichment/validation APIs. (By contrast, `demand-signals.md:109` properly forbids auto-sending outreach.) **Fix:** Add an explicit confirmation gate before paid enrichment/validation runs.
- **notes:**
  - `references/saas-prospecting.md:68` instructs running unbundled `node tools/clis/github-prospects.js` (`source.json:49` declares `executes_code: false`).
  - `R24` transparency: `SKILL.md:271` discloses **Truelist** is built by the repository's maintainer (`"say so if you name it"`) and `references/data-sources.md:260` discloses **Ploy** as a Verified Partner; however, `SKILL.md:217`, `references/saas-prospecting.md:71`, and `references/data-sources.md:123-138` recommend Truelist without repeating the disclosure locally.
  - Strong positives: explicit prompt-injection warning (`references/demand-signals.md:7`), explicit not-legal-advice disclaimer and comprehensive GDPR/PECR/CAN-SPAM/CASL/TCPA/anti-scraping rules (`references/compliance.md:5`).
- **summary:** Exceptionally thorough, compliance-conscious prospecting skill with prompt-injection guidance; needs two small fixes (`R9` link removal in `demand-signals.md:123` and explicit credit-spend confirmation gate matching `source.json`).
