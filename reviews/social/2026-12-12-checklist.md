# Review record: social

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (Class C).

Checked:
- The upstream diff matches CHANGES.md.
- I read every file. Listening is limited to the named services and fetched posts are treated as data. The browser is used only on explicit request. Each post is approved before scheduling.

Blockers:
- `SKILL.md` lines 350–353 tell the agent to "Check the [tools registry](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md) for guides". This is an unpinned, mutable file on an undeclared domain, and the agent is told to follow it (R4, R12).

Proposed changes:
1. `SKILL.md` lines 350–353: delete the tools-registry sentence. The nearby "Magister … built by this repository's maintainer; say so if you name it" may stay; it is disclosed and optional, so it complies with R24. Reason: R4/R12.
2. `references/short-form-video.md` line 253: remove the reference to `tools/REGISTRY.md`, which is outside the folder and dangling.
3. `references/platforms.md` line 212: make the influencer-marketing link plain text, or pin it to the commit. Reason: an unpinned link to another skill.
4. `SKILL.md` line 428: "Captions increase watch time by 25-40%" → "Captions usually help retention, since many people watch without sound." Make the same change in `platforms.md` for "Reels get 2x reach of static posts", and say the best-time tables are rough starting points to test. Reason: unsourced statistics.
5. Add one line at the top of `references/reverse-engineering.md` and `references/post-templates.md`: "SKILL.md's 'No AI Tells' rules override the examples here." Alternatively, edit these examples:
   - "Short. Breathe. Land." broetry
   - "Agree or disagree?", "Tag someone who needs this", "Am I wrong?" and "Which resonates most with you?"
   - "I was terrified…" manufactured vulnerability

   Reason: the skill contradicts itself (honesty).
6. `references/reverse-engineering.md` step 2: rename "SCRAPE — Collect Posts at Scale" to "Collect", and lower "500–1000+ posts" to a sample the user gathers or exports. Reason: conflicts with the skill's own no-scraping rule.
7. The reverse-engineering "$50K" hook example: label it hypothetical.

Decide:
- Is browser access to linkedin.com, x.com and the Chinese platforms, on explicit per-use request, acceptable in the hosted copy?
- Evidence: curl and jq were absent in the sandbox, so no network path was exercised.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class C: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/social/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
