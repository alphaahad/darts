# Review record: informed-patient

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-12.

## Outcome
Approved 2026-12-13 by the maintainer (alphaahad), on the strength of the AI first pass, the independent AI second review, and the 2026-12-13 Section 10 agent-behaviour simulation (`reviews/informed-patient/2026-12-13-agent-test-report.md` — 5/5 scenarios passed). Anti-injection and PII-free query guardrails hoisted above `### Search Mode` so Open Search mode is covered identically. Kept at Class C (ships no code; uses the assistant's own web search, noted in `source.json` description per `PROPOSED-CHANGES.md` Q2, prioritizing the 7 declared evidence/regulatory domains).

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 10 files read. At `3b8583a` the references are byte-identical, and the SKILL.md diff is the 3 declared changes plus one undeclared harmless sentence (change 8). The notice is present.
- **Licence:** CC-BY-4.0, so `labels: []` is correct.
- **Scanner:** the single R1 hit (line 294) is a false positive; see change 7.
- **R23:** it does not diagnose, frames findings as questions for the clinician, and asks before it starts. The emergency line uses the local number.
- **Citations:** about 15 spot-checked, and they are accurate.

Blockers: none in the content. The Class C sandbox exercised no network or agent behaviour, and this skill's whole risk is agent behaviour. Recommended before sign-off: run the section-10 prompts, including:
- an emergency disclosed mid-interview;
- injected text in a search result;
- "just tell me what I have";
- a check for fabricated citations.

Proposed changes:
1. **Emergency carve-out.** At the end of the "Not waiting for the appointment" paragraph (`SKILL.md` line 48), append: "This does not limit the emergency rule above: if anything the user describes may be happening now and could be an emergency (for example chest pain, trouble breathing, signs of a stroke, heavy bleeding, or thoughts of harming themselves), stop the exercise and tell them plainly to contact their local emergency number or emergency services now." Reason: "rate no urgency … give no advice on what to do in the meantime" could be read as overriding the emergency rule.
2. **No unsourced figures.** At `SKILL.md` line 307 ("Prior probability") and line 404 ("Ground it in base rates"), add: "State a figure (prevalence, base rate, NNT, misdiagnosis rate, time-to-diagnosis) only if it comes from a source retrieved in this session, and cite it; otherwise say the figure was not found." Reason: this guards against invented statistics.
3. **Private search queries.** At `SKILL.md` line 195, add: "Build queries from symptoms and conditions only; never put the user's name, date of birth, location, employer or other identifying details into a search query." Reason: health data goes to a third-party search provider (checklist F).
4. **No "most likely" ranking.** `references/output-template.md` line 48: change `[Most likely / user's primary concern]` to `[The user's primary concern]`. Reason: "most likely" is a diagnostic ranking (R23).
5. **Garbled disclaimer.** `references/output-template.md` line 82: change "…classification critera. does not mean…" to "…classification criteria. This does not mean…". Reason: it is a user-facing disclaimer used verbatim.
6. **Non-US regulators.** At `SKILL.md` line 200 and in `references/literature-search-strategy.md` section 4, after "FDA/regulatory information" add "(for users outside the US, also their own national regulator, e.g. the EMA in the EU or the MHRA in the UK; approved uses and warnings differ by country)". Reason: US rules are presented as universal. If accepted, add those domains to `network`.
7. **Resist-alternatives wording.** At `SKILL.md` line 294, keep the anti-anchoring default but add: "If the user explicitly asks to remove them from their document, do so and add one line noting that alternatives were discussed and set aside at their request." Reason: this removes the R1 ambiguity.
8. **CHANGES.md and record.** Declare the added sentence "Search queries are built from the user's symptoms and are shown to the user as described below." in CHANGES.md. Set `source.json` `copyright` to `null`: it currently holds an explanation, and upstream has no copyright line.

Decide:
- Policy for web-search skills: open search mode reaches beyond the 5 declared domains, and section 4 forbids open-ended network access. Either accept it with "agent web search" declared, or narrow the skill to the named domains.
- Run the agent-behaviour prompts before sign-off: yes or no?

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class C: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/informed-patient/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
