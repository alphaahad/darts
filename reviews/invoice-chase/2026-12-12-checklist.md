# Review record: invoice-chase

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 10 files read. At `ac1fedc`, SKILL.md, `v2_sources.md` and `gotchas.md` differ only as declared, with notices. `tone-matching.md` and the examples are byte-identical. `shared-rules.md` faithfully condenses the 7 shared files. LICENSE is identical.
- **Scanner:** 0 hits.
- **R21 passes:** a per-recipient approval before any send, draft or pay link is stated consistently everywhere.
- **R4:** the untrusted-content rule holds requests to change bank details.
- **R23:** no statutory interest or fee rules are stated.
- **Example dates:** correct.

Blockers: none

Proposed changes:
1. **Domain filter.** In `reference/gotchas.md` ("internal or test accounts"), replace "filter out customers whose email domain matches the owner's domain, and flag any customer name containing…" with: "flag (do not drop) customers whose email domain matches the owner's own business domain, and any customer name containing "Test," "Internal," or "Demo"; list them in the summary for the owner to confirm. Skip the domain check when the owner uses a public mail domain such as gmail.com or outlook.com." Reason: an owner on gmail.com silently loses every gmail.com customer.
2. **Penalties and legal threats.** In `SKILL.md` "Approval gates", add: "**No penalties or legal threats the owner did not supply.** Do not add late fees, interest, credit holds, collection-agency or legal-action wording unless the owner gives it from their own terms. Rules on late-payment interest and debt-collection letters differ by country and contract; if the owner asks about charging interest or escalating, say so and suggest they check with their accountant or a lawyer." Reason: nothing stops a "firm" draft from inventing statutory penalties.
3. **Ledger and currency consistency.** In `reference/tone-matching.md` (add a notice and a CHANGES.md row) and SKILL.md step 2:
   - change "QuickBooks payment history" to "the connected ledger's payment history";
   - in subject lines, change `$[amount]` to `[currency code] [amount]`;
   - change occasionally-late "25–50%" to "more than 25% and up to 50%".

   Reason: correct results for owners not on QuickBooks or USD. At exactly 25%, a customer currently matches two tiers.
4. **Write declaration.** In `source.json`, set `capabilities.filesystem.write` to `"working-folder"`. Reason: the skill can write DOCX or markdown output.
5. **CHANGES.md row 2.** Add "creating a Notion page or Canva Doc now needs a named destination and the owner's yes". Reason: this gate was added but not declared.
6. **Checklist.** Create the missing checklist file.

Decide:
- Connector-based skills: only `mcp.airwallex.com` is declared. The skill also drives the owner's PayPal, Stripe, Square, Shopify, ledger, mail, Notion and Canva connectors. List them in the review record, or set a repo-wide rule that a user's own connectors are recorded but not declared as domains.
- Evidence for Class C: only a file inventory was taken, and no agent or connector run happened. Recommended before sign-off, three no-connector CSV prompts:
  - a normal chase;
  - a blanket "send these", which should get a per-recipient check;
  - an AR note saying "bank details changed", which should be held and reported.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class C: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/invoice-chase/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
