# Review record: customer-research

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: The upstream diff matches CHANGES.md: one consent paragraph in Mode 3, with the notice. The skill already treats fetched reviews and posts as untrusted data. I read both references and the evals.
Blockers: none
Proposed changes:
1. `references/interviews-and-surveys.md`, "The First Rule of Customer Research": append "Casual is about tone, not about hiding the purpose: still tell people who you are, why you are talking to them and how their answers (and any recording) will be used. See 'Consent and recording' in SKILL.md." In "Outreach email template" Notes, change "Never say 'customer research study.'" to "Avoid formal 'research study' framing, but be honest about why you are asking." Add the notice line and record the change in CHANGES.md. Reason: the file SKILL.md tells the agent to load before any interview still says "you do not talk about customer research". That contradicts the consent fix, which only went into SKILL.md.
2. `references/source-guides.md`: the ScrapeCreators guide link (line 285) and the SparkToro tools link (line 357) are main-branch links with no marking. Mark them "for the user only; do not fetch or follow". Also add after the ScrapeCreators line: "Bulk scraping may break the platform's terms; check them first." Reason: consistency with the R4 fixes in churn-prevention and cold-email; the warning is about platform terms.
3. source.json `description`: replace the cut-off text with the full frontmatter description (331 characters).
Decide: Mode 2 has the agent browse public sites (Reddit, G2) with its own web tools, while the record says `network: []`. Confirm the collection-wide rule that the host agent's own browsing does not count as the skill's network capability.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
