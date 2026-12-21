# Class B/C sandbox queue - 2026-12-21

All awaiting Class B/C skills were run through `.github/workflows/sandbox.yml` by
`sandbox_queue.py` and their reports written to `reviews/<id>/2026-12-21-sandbox-report.md`.

- Skills in queue: **197**
- Reports written: **197** (missing: 0)
- Verdicts: CLEAN 33, REVIEW 164
- Coverage: full/script run 27, PARTIAL instruction-only inventory 170

A `REVIEW` verdict on an instruction-only skill means the container inventory command
itself read `/etc/group`; it is not a finding against the skill. Instruction-only skills
are marked PARTIAL because the CLI container covers the inventory, not agent behaviour;
agent-behaviour prompt tests remain a separate sign-off requirement.

## Common findings

- 164x: REVIEW: read outside skill, work and system paths: /etc/group

## Per-skill results

| Skill | Class | Verdict | Check | Run | Findings |
|---|---|---|---|---|---|
| `ab-test-analysis` | B | REVIEW | instruction-only inventory | `50871342125` | REVIEW: read outside skill, work and system paths: /etc/group |
| `academy-guide` | C | REVIEW | instruction-only inventory | `50871348674` | REVIEW: read outside skill, work and system paths: /etc/group |
| `ad-creative` | C | REVIEW | instruction-only inventory | `50871355350` | REVIEW: read outside skill, work and system paths: /etc/group |
| `add-office365` | C | REVIEW | instruction-only inventory | `50871362332` | REVIEW: read outside skill, work and system paths: /etc/group |
| `aeo-optimizer` | C | REVIEW | instruction-only inventory | `50871368751` | REVIEW: read outside skill, work and system paths: /etc/group |
| `agency-socials` | C | REVIEW | instruction-only inventory | `50871375052` | REVIEW: read outside skill, work and system paths: /etc/group |
| `agent-launcher-orchestrator` | C | CLEAN | python script check | `50871382017` | none |
| `agent-run-forensics` | B | CLEAN | python script check | `50871389341` | none |
| `ai-seo-report` | C | REVIEW | instruction-only inventory | `50871396571` | REVIEW: read outside skill, work and system paths: /etc/group |
| `air-quality` | C | REVIEW | instruction-only inventory | `50871404133` | REVIEW: read outside skill, work and system paths: /etc/group |
| `antfu-repo-security` | C | REVIEW | instruction-only inventory | `50871496449` | REVIEW: read outside skill, work and system paths: /etc/group |
| `api-design-reviewer` | B | CLEAN | python script check | `50871504104` | none |
| `arabic-poetry` | C | REVIEW | instruction-only inventory | `50871511340` | REVIEW: read outside skill, work and system paths: /etc/group |
| `asc-crash-triage` | C | REVIEW | instruction-only inventory | `50871579620` | REVIEW: read outside skill, work and system paths: /etc/group |
| `async-standup-compiler` | C | REVIEW | instruction-only inventory | `50871588065` | REVIEW: read outside skill, work and system paths: /etc/group |
| `atlassian-templates` | C | CLEAN | python script check | `50871594841` | none |
| `basin` | C | REVIEW | instruction-only inventory | `50871602591` | REVIEW: read outside skill, work and system paths: /etc/group |
| `blog-refresher` | C | REVIEW | instruction-only inventory | `50871608650` | REVIEW: read outside skill, work and system paths: /etc/group |
| `brandkit` | C | REVIEW | instruction-only inventory | `50871614325` | REVIEW: read outside skill, work and system paths: /etc/group |
| `browse-flows` | C | REVIEW | instruction-only inventory | `50871621440` | REVIEW: read outside skill, work and system paths: /etc/group |
| `bun-cloudflare-workers` | C | REVIEW | instruction-only inventory | `50871713376` | REVIEW: read outside skill, work and system paths: /etc/group |
| `call-prep` | C | REVIEW | instruction-only inventory | `50871720926` | REVIEW: read outside skill, work and system paths: /etc/group |
| `cf-cli` | C | REVIEW | instruction-only inventory | `50871727719` | REVIEW: read outside skill, work and system paths: /etc/group |
| `charter` | B | CLEAN | shell syntax check | `50871735245` | none |
| `check-links` | B | REVIEW | instruction-only inventory | `50871742261` | REVIEW: read outside skill, work and system paths: /etc/group |
| `claude-design-system-architect` | C | REVIEW | instruction-only inventory | `50871751780` | REVIEW: read outside skill, work and system paths: /etc/group |
| `cli-e2e-testcase-writer` | C | REVIEW | instruction-only inventory | `50871760321` | REVIEW: read outside skill, work and system paths: /etc/group |
| `cloud-uploader` | C | REVIEW | instruction-only inventory | `50871853474` | REVIEW: read outside skill, work and system paths: /etc/group |
| `cloudflare-app-bootstrap` | C | REVIEW | instruction-only inventory | `50871859929` | REVIEW: read outside skill, work and system paths: /etc/group |
| `cloudflare-email-service` | C | REVIEW | instruction-only inventory | `50871866569` | REVIEW: read outside skill, work and system paths: /etc/group |
| `codex` | C | REVIEW | instruction-only inventory | `50871873176` | REVIEW: read outside skill, work and system paths: /etc/group |
| `cohort-curve-model` | B | CLEAN | python script check | `50871946020` | none |
| `collab-proof` | C | REVIEW | instruction-only inventory | `50871951377` | REVIEW: read outside skill, work and system paths: /etc/group |
| `competitor-social-research` | C | REVIEW | instruction-only inventory | `50871960660` | REVIEW: read outside skill, work and system paths: /etc/group |
| `connect-recommend` | C | REVIEW | instruction-only inventory | `50871967514` | REVIEW: read outside skill, work and system paths: /etc/group |
| `connecting-streamlit-to-snowflake` | C | REVIEW | instruction-only inventory | `50871974786` | REVIEW: read outside skill, work and system paths: /etc/group |
| `contact-actions` | C | REVIEW | instruction-only inventory | `50871982858` | REVIEW: read outside skill, work and system paths: /etc/group |
| `content-repurposing` | C | REVIEW | instruction-only inventory | `50872070647` | REVIEW: read outside skill, work and system paths: /etc/group |
| `context-crusher` | B | CLEAN | python script check | `50872078688` | none |
| `creator-profile-teardown` | C | REVIEW | instruction-only inventory | `50872085737` | REVIEW: read outside skill, work and system paths: /etc/group |
| `crypto-prices` | C | REVIEW | instruction-only inventory | `50872093275` | REVIEW: read outside skill, work and system paths: /etc/group |
| `csat-nps-analysis` | B | CLEAN | python script check | `50872099142` | none |
| `dashboard` | B | REVIEW | instruction-only inventory | `50872178192` | REVIEW: read outside skill, work and system paths: /etc/group |
| `data-retention-policy` | B | CLEAN | python script check | `50872184611` | none |
| `deck-from-doc` | C | REVIEW | instruction-only inventory | `50872191357` | REVIEW: read outside skill, work and system paths: /etc/group |
| `deepseek-usage` | C | REVIEW | instruction-only inventory | `50872197499` | REVIEW: read outside skill, work and system paths: /etc/group |
| `defold-docs-fetch` | C | REVIEW | instruction-only inventory | `50872204711` | REVIEW: read outside skill, work and system paths: /etc/group |
| `demo-data-generator` | B | REVIEW | instruction-only inventory | `50872290979` | REVIEW: read outside skill, work and system paths: /etc/group |
| `design-screen` | C | REVIEW | instruction-only inventory | `50872297495` | REVIEW: read outside skill, work and system paths: /etc/group |
| `diagnose-flow` | C | REVIEW | instruction-only inventory | `50872303696` | REVIEW: read outside skill, work and system paths: /etc/group |
| `dictionary-lookup` | C | REVIEW | instruction-only inventory | `50872310416` | REVIEW: read outside skill, work and system paths: /etc/group |
| `dns-lookup` | C | REVIEW | instruction-only inventory | `50872392675` | REVIEW: read outside skill, work and system paths: /etc/group |
| `doc-restructure-live` | C | REVIEW | instruction-only inventory | `50872399897` | REVIEW: read outside skill, work and system paths: /etc/group |
| `docx` | B | CLEAN | python script check | `50872406620` | none |
| `docx-manipulation` | B | REVIEW | instruction-only inventory | `50872413182` | REVIEW: read outside skill, work and system paths: /etc/group |
| `durable-objects` | C | REVIEW | instruction-only inventory | `50872419964` | REVIEW: read outside skill, work and system paths: /etc/group |
| `earthquake-watch` | C | REVIEW | instruction-only inventory | `50872426891` | REVIEW: read outside skill, work and system paths: /etc/group |
| `eas-hosting` | C | REVIEW | instruction-only inventory | `50872518205` | REVIEW: read outside skill, work and system paths: /etc/group |
| `eas-simulator` | C | REVIEW | instruction-only inventory | `50872525667` | REVIEW: read outside skill, work and system paths: /etc/group |
| `enrich-lead` | C | REVIEW | instruction-only inventory | `50872533278` | REVIEW: read outside skill, work and system paths: /etc/group |
| `ev-vs-gas` | B | CLEAN | python script check | `50872539868` | none |
| `expo-migrate-module` | C | REVIEW | instruction-only inventory | `50872633438` | REVIEW: read outside skill, work and system paths: /etc/group |
| `fable-review` | C | REVIEW | instruction-only inventory | `50872641983` | REVIEW: read outside skill, work and system paths: /etc/group |
| `frameworks-on-cloudflare` | C | REVIEW | instruction-only inventory | `50872652723` | REVIEW: read outside skill, work and system paths: /etc/group |
| `get-started` | C | REVIEW | instruction-only inventory | `50872662409` | REVIEW: read outside skill, work and system paths: /etc/group |
| `git-workflow` | C | REVIEW | instruction-only inventory | `50872670572` | REVIEW: read outside skill, work and system paths: /etc/group |
| `git-workflow-and-versioning` | C | REVIEW | instruction-only inventory | `50872678429` | REVIEW: read outside skill, work and system paths: /etc/group |
| `github-actions` | C | REVIEW | instruction-only inventory | `50872779357` | REVIEW: read outside skill, work and system paths: /etc/group |
| `github-repo-vitals` | C | REVIEW | instruction-only inventory | `50872787588` | REVIEW: read outside skill, work and system paths: /etc/group |
| `google-maps-search-api-skill` | C | CLEAN | python script check | `50872796312` | none |
| `gws-events-subscribe` | C | REVIEW | instruction-only inventory | `50872803240` | REVIEW: read outside skill, work and system paths: /etc/group |
| `gws-gmail-read` | C | REVIEW | instruction-only inventory | `50872876622` | REVIEW: read outside skill, work and system paths: /etc/group |
| `gws-workflow-meeting-prep` | C | REVIEW | instruction-only inventory | `50872883506` | REVIEW: read outside skill, work and system paths: /etc/group |
| `handoff` | B | CLEAN | python script check | `50872889864` | none |
| `hn-digest` | C | REVIEW | instruction-only inventory | `50872896783` | REVIEW: read outside skill, work and system paths: /etc/group |
| `huggingface-datasets` | C | REVIEW | instruction-only inventory | `50872902196` | REVIEW: read outside skill, work and system paths: /etc/group |
| `huggingface-hf-jobs` | C | REVIEW | instruction-only inventory | `50872910118` | REVIEW: read outside skill, work and system paths: /etc/group |
| `huggingface-papers` | C | REVIEW | instruction-only inventory | `50872996434` | REVIEW: read outside skill, work and system paths: /etc/group |
| `huggingface-spaces` | C | REVIEW | instruction-only inventory | `50873002456` | REVIEW: read outside skill, work and system paths: /etc/group |
| `import-audio` | C | REVIEW | instruction-only inventory | `50873009432` | REVIEW: read outside skill, work and system paths: /etc/group |
| `incident-commander` | B | CLEAN | python script check | `50873015943` | none |
| `instagram-post-downloader` | C | REVIEW | instruction-only inventory | `50873086336` | REVIEW: read outside skill, work and system paths: /etc/group |
| `islamic-finance` | C | REVIEW | instruction-only inventory | `50873093719` | REVIEW: read outside skill, work and system paths: /etc/group |
| `iss-tracker` | C | REVIEW | instruction-only inventory | `50873100894` | REVIEW: read outside skill, work and system paths: /etc/group |
| `issue-triage-live` | C | REVIEW | instruction-only inventory | `50873107760` | REVIEW: read outside skill, work and system paths: /etc/group |
| `kubernetes-operator` | B | CLEAN | python script check | `50873114361` | none |
| `last-30-days-research` | C | REVIEW | instruction-only inventory | `50873121292` | REVIEW: read outside skill, work and system paths: /etc/group |
| `link-to-note` | C | REVIEW | instruction-only inventory | `50873203289` | REVIEW: read outside skill, work and system paths: /etc/group |
| `linux` | C | REVIEW | instruction-only inventory | `50873210520` | REVIEW: read outside skill, work and system paths: /etc/group |
| `list-connections` | C | REVIEW | instruction-only inventory | `50873218337` | REVIEW: read outside skill, work and system paths: /etc/group |
| `live-polls` | C | REVIEW | instruction-only inventory | `50873225165` | REVIEW: read outside skill, work and system paths: /etc/group |
| `logfire-query` | C | REVIEW | instruction-only inventory | `50873231522` | REVIEW: read outside skill, work and system paths: /etc/group |
| `manager-report` | C | REVIEW | instruction-only inventory | `50873307882` | REVIEW: read outside skill, work and system paths: /etc/group |
| `mcp-oauth-triage` | C | CLEAN | python script check | `50873314562` | none |
| `mcp-server-builder` | B | CLEAN | python script check | `50873321942` | none |
| `meeting-prep-live` | C | REVIEW | instruction-only inventory | `50873327586` | REVIEW: read outside skill, work and system paths: /etc/group |
| `messaging-the-human` | C | REVIEW | instruction-only inventory | `50873333842` | REVIEW: read outside skill, work and system paths: /etc/group |
| `mpp-stripe-client` | C | REVIEW | instruction-only inventory | `50873411751` | REVIEW: read outside skill, work and system paths: /etc/group |
| `music-video` | C | REVIEW | instruction-only inventory | `50873419409` | REVIEW: read outside skill, work and system paths: /etc/group |
| `nextjs-on-cloudflare` | C | REVIEW | instruction-only inventory | `50873426987` | REVIEW: read outside skill, work and system paths: /etc/group |
| `notebooklm-connector` | C | REVIEW | instruction-only inventory | `50873433820` | REVIEW: read outside skill, work and system paths: /etc/group |
| `notion-db-hygiene` | C | REVIEW | instruction-only inventory | `50873440821` | REVIEW: read outside skill, work and system paths: /etc/group |
| `nse-options` | C | REVIEW | instruction-only inventory | `50873517864` | REVIEW: read outside skill, work and system paths: /etc/group |
| `offer-comparison` | B | CLEAN | python script check | `50870928047` | none |
| `on-page` | C | REVIEW | instruction-only inventory | `50873523956` | REVIEW: read outside skill, work and system paths: /etc/group |
| `package-health` | C | REVIEW | instruction-only inventory | `50873530482` | REVIEW: read outside skill, work and system paths: /etc/group |
| `paper-plan` | C | REVIEW | instruction-only inventory | `50873538223` | REVIEW: read outside skill, work and system paths: /etc/group |
| `paper-slides` | C | REVIEW | instruction-only inventory | `50873545530` | REVIEW: read outside skill, work and system paths: /etc/group |
| `paper-write` | C | REVIEW | instruction-only inventory | `50873625141` | REVIEW: read outside skill, work and system paths: /etc/group |
| `paperclip-board` | C | REVIEW | instruction-only inventory | `50873632622` | REVIEW: read outside skill, work and system paths: /etc/group |
| `pptx` | B | CLEAN | python script check | `50873639902` | none |
| `pr-link-issue` | C | REVIEW | instruction-only inventory | `50873646328` | REVIEW: read outside skill, work and system paths: /etc/group |
| `pr-review-expert` | C | REVIEW | instruction-only inventory | `50873653272` | REVIEW: read outside skill, work and system paths: /etc/group |
| `pr-screenshots` | C | REVIEW | instruction-only inventory | `50873733879` | REVIEW: read outside skill, work and system paths: /etc/group |
| `pr-writer` | C | REVIEW | instruction-only inventory | `50873740336` | REVIEW: read outside skill, work and system paths: /etc/group |
| `pricing-calculator` | B | CLEAN | python script check | `50873747199` | none |
| `prisma-compute` | C | REVIEW | instruction-only inventory | `50873755446` | REVIEW: read outside skill, work and system paths: /etc/group |
| `probe-sdk` | C | REVIEW | instruction-only inventory | `50873761834` | REVIEW: read outside skill, work and system paths: /etc/group |
| `programmable-flow-protection` | C | REVIEW | instruction-only inventory | `50873842666` | REVIEW: read outside skill, work and system paths: /etc/group |
| `prospect` | C | REVIEW | instruction-only inventory | `50873849610` | REVIEW: read outside skill, work and system paths: /etc/group |
| `prospecting` | C | REVIEW | instruction-only inventory | `50873858115` | REVIEW: read outside skill, work and system paths: /etc/group |
| `public-relations` | C | REVIEW | instruction-only inventory | `50873864158` | REVIEW: read outside skill, work and system paths: /etc/group |
| `pytdc` | C | CLEAN | python script check | `50873871214` | none |
| `pyzotero` | C | REVIEW | instruction-only inventory | `50873951862` | REVIEW: read outside skill, work and system paths: /etc/group |
| `rag-eval` | B | CLEAN | python script check | `50873958397` | none |
| `readonly-mcp-wrapper` | B | REVIEW | instruction-only inventory | `50873965044` | REVIEW: read outside skill, work and system paths: /etc/group |
| `readwise-cli` | C | REVIEW | instruction-only inventory | `50873971752` | REVIEW: read outside skill, work and system paths: /etc/group |
| `reddit-serp` | C | REVIEW | instruction-only inventory | `50873977810` | REVIEW: read outside skill, work and system paths: /etc/group |
| `remotion` | B | REVIEW | instruction-only inventory | `50874054227` | REVIEW: read outside skill, work and system paths: /etc/group |
| `requesthunt` | C | REVIEW | instruction-only inventory | `50874060460` | REVIEW: read outside skill, work and system paths: /etc/group |
| `review-a-skill` | C | REVIEW | instruction-only inventory | `50874067349` | REVIEW: read outside skill, work and system paths: /etc/group |
| `roi-attribution` | C | REVIEW | instruction-only inventory | `50874074277` | REVIEW: read outside skill, work and system paths: /etc/group |
| `rowan` | C | REVIEW | instruction-only inventory | `50874081277` | REVIEW: read outside skill, work and system paths: /etc/group |
| `run-experiment` | C | REVIEW | instruction-only inventory | `50874162982` | REVIEW: read outside skill, work and system paths: /etc/group |
| `run-without-you` | C | CLEAN | python script check | `50874170511` | none |
| `runway-monte-carlo` | B | CLEAN | python script check | `50874176952` | none |
| `saas-landing-builder` | C | CLEAN | python script check | `50874183762` | none |
| `salary-negotiation` | B | CLEAN | python script check | `50874189934` | none |
| `sandbox-migrate-to-next` | C | REVIEW | instruction-only inventory | `50874271818` | REVIEW: read outside skill, work and system paths: /etc/group |
| `saudi-food` | C | REVIEW | instruction-only inventory | `50874278362` | REVIEW: read outside skill, work and system paths: /etc/group |
| `saudi-pay` | C | REVIEW | instruction-only inventory | `50874284258` | REVIEW: read outside skill, work and system paths: /etc/group |
| `saudi-procurement` | C | REVIEW | instruction-only inventory | `50874292439` | REVIEW: read outside skill, work and system paths: /etc/group |
| `scribe` | C | REVIEW | instruction-only inventory | `50874299779` | REVIEW: read outside skill, work and system paths: /etc/group |
| `scribiz` | C | REVIEW | instruction-only inventory | `50874376945` | REVIEW: read outside skill, work and system paths: /etc/group |
| `seaborn` | B | REVIEW | instruction-only inventory | `50874383753` | REVIEW: read outside skill, work and system paths: /etc/group |
| `sec-edgar` | C | REVIEW | instruction-only inventory | `50874389141` | REVIEW: read outside skill, work and system paths: /etc/group |
| `sequence-load` | C | REVIEW | instruction-only inventory | `50874395576` | REVIEW: read outside skill, work and system paths: /etc/group |
| `serverless-modal` | C | REVIEW | instruction-only inventory | `50874402977` | REVIEW: read outside skill, work and system paths: /etc/group |
| `share-a-library` | C | REVIEW | instruction-only inventory | `50874485997` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-checkout-abandonment-report` | C | REVIEW | instruction-only inventory | `50874492995` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-collection-reorganization` | C | REVIEW | instruction-only inventory | `50874500770` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-delivery-time-analysis` | C | REVIEW | instruction-only inventory | `50874508641` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-discount-roi-calculator` | C | REVIEW | instruction-only inventory | `50874516605` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-fulfillment-location-routing` | C | REVIEW | instruction-only inventory | `50874598796` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-fulfillment-status-digest` | C | REVIEW | instruction-only inventory | `50874606288` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-inventory-transfer-between-locations` | C | REVIEW | instruction-only inventory | `50874613919` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-order-hold-and-release` | C | REVIEW | instruction-only inventory | `50874620433` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-payout-reconciliation` | C | REVIEW | instruction-only inventory | `50874628074` | REVIEW: read outside skill, work and system paths: /etc/group |
| `shopify-admin-promo-code-bulk-generator` | C | REVIEW | instruction-only inventory | `50874704484` | REVIEW: read outside skill, work and system paths: /etc/group |
| `simpy` | B | CLEAN | python script check | `50874712003` | none |
| `skill-builder` | C | REVIEW | instruction-only inventory | `50874718515` | REVIEW: read outside skill, work and system paths: /etc/group |
| `slack-notifications-setup` | C | REVIEW | instruction-only inventory | `50874724880` | REVIEW: read outside skill, work and system paths: /etc/group |
| `slide-deck` | B | CLEAN | python script check | `50874731563` | none |
| `social-listening-brief` | C | REVIEW | instruction-only inventory | `50874809395` | REVIEW: read outside skill, work and system paths: /etc/group |
| `solar-breakeven` | B | CLEAN | python script check | `50874816192` | none |
| `sports-scores` | C | REVIEW | instruction-only inventory | `50874824316` | REVIEW: read outside skill, work and system paths: /etc/group |
| `spreadsheet-audit-live` | C | REVIEW | instruction-only inventory | `50874830793` | REVIEW: read outside skill, work and system paths: /etc/group |
| `stage-launch` | C | CLEAN | python script check | `50874838015` | none |
| `statsmodels` | B | REVIEW | instruction-only inventory | `50874912306` | REVIEW: read outside skill, work and system paths: /etc/group |
| `stock-snapshot` | C | REVIEW | instruction-only inventory | `50874920303` | REVIEW: read outside skill, work and system paths: /etc/group |
| `substack-notes-scraper` | C | REVIEW | instruction-only inventory | `50874927178` | REVIEW: read outside skill, work and system paths: /etc/group |
| `sun-and-moon` | C | REVIEW | instruction-only inventory | `50874933809` | REVIEW: read outside skill, work and system paths: /etc/group |
| `supabase` | C | REVIEW | instruction-only inventory | `50874940780` | REVIEW: read outside skill, work and system paths: /etc/group |
| `sympy` | B | REVIEW | instruction-only inventory | `50875015462` | REVIEW: read outside skill, work and system paths: /etc/group |
| `tamarind` | C | REVIEW | instruction-only inventory | `50875022756` | REVIEW: read outside skill, work and system paths: /etc/group |
| `thread-to-decision-live` | C | REVIEW | instruction-only inventory | `50875028668` | REVIEW: read outside skill, work and system paths: /etc/group |
| `thumbnail-creator` | C | REVIEW | instruction-only inventory | `50875034746` | REVIEW: read outside skill, work and system paths: /etc/group |
| `tiledbvcf` | C | REVIEW | instruction-only inventory | `50875041618` | REVIEW: read outside skill, work and system paths: /etc/group |
| `torchdrug` | C | REVIEW | instruction-only inventory | `50875121292` | REVIEW: read outside skill, work and system paths: /etc/group |
| `trail-checkin` | B | CLEAN | python script check | `50875127940` | none |
| `transformers` | C | REVIEW | instruction-only inventory | `50875134530` | REVIEW: read outside skill, work and system paths: /etc/group |
| `triage-frontend-issues` | C | REVIEW | instruction-only inventory | `50875140909` | REVIEW: read outside skill, work and system paths: /etc/group |
| `triage-inbox` | C | REVIEW | instruction-only inventory | `50875147361` | REVIEW: read outside skill, work and system paths: /etc/group |
| `usfiscaldata` | C | REVIEW | instruction-only inventory | `50875222483` | REVIEW: read outside skill, work and system paths: /etc/group |
| `vaex` | B | REVIEW | instruction-only inventory | `50875228619` | REVIEW: read outside skill, work and system paths: /etc/group |
| `virtual-agent` | C | REVIEW | instruction-only inventory | `50875234626` | REVIEW: read outside skill, work and system paths: /etc/group |
| `watchlist` | C | REVIEW | instruction-only inventory | `50875241174` | REVIEW: read outside skill, work and system paths: /etc/group |
| `whiteboard` | C | REVIEW | instruction-only inventory | `50875247317` | REVIEW: read outside skill, work and system paths: /etc/group |
| `wiki-summary` | C | REVIEW | instruction-only inventory | `50875320025` | REVIEW: read outside skill, work and system paths: /etc/group |
| `wjs-voicedrop-reading-aloud` | C | REVIEW | instruction-only inventory | `50875326206` | REVIEW: read outside skill, work and system paths: /etc/group |
| `word-document` | B | CLEAN | python script check | `50875332752` | none |
| `workers-profiling` | C | REVIEW | instruction-only inventory | `50875339239` | REVIEW: read outside skill, work and system paths: /etc/group |
| `wowerpoint` | C | REVIEW | instruction-only inventory | `50875346332` | REVIEW: read outside skill, work and system paths: /etc/group |
| `wrangler` | C | REVIEW | instruction-only inventory | `50875431563` | REVIEW: read outside skill, work and system paths: /etc/group |
| `xlsx` | B | CLEAN | python script check | `50875439677` | none |
| `zoom-mcp` | C | REVIEW | instruction-only inventory | `50875447230` | REVIEW: read outside skill, work and system paths: /etc/group |
| `zoomeye-org-search` | C | REVIEW | instruction-only inventory | `50875455189` | REVIEW: read outside skill, work and system paths: /etc/group |
