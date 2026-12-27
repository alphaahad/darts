# Second review: `enrich-lead`

- Reviewer: independent AI second review (`research` subagent, Chunk 3, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### 13. `enrich-lead`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (73 lines), `SKILL.md` (82 lines), `CHANGES.md` (3 lines), `LICENSE` (212 lines)
- **blockers:**
  - `LICENSE:205-212` (`CREDITS.md` §4, integrity check): Unexpected garbled trailing text appended after the Apache-2.0 licence text:
    `Syntax-file, code seperations,code vault integeted with css definition. / Pre-recordec, pre-tested, elements to capture elements into Packeted-User-Relations to capture - [ / pre-requisites, statements, recorded-cams / , cams-data / , data, input() / ]`.
    Appears to be an upstream artifact rather than a coherent injection, but **fix:** verify verbatim against upstream `anthropics/knowledge-work-plugins` @ `8c4d3998a134409430a7596fff7167de6260ed16` and replace with a clean Apache-2.0 `LICENSE` if corrupted (documenting any Darts change in `CHANGES.md`).
  - `SKILL.md:35,42` (`SAFETY.md` `R16`/`R21`, privacy): Line 35 requires telling the user about the 1 Apollo credit cost and stopping for explicit confirmation before setting `reveal_personal_emails` to `true`, but line 42 unconditionally directs `- Set reveal_personal_emails to true`. **Fix:** Update line 42 to "Set `reveal_personal_emails` to `true` **only after** explicit user confirmation; otherwise omit or set `false`", and clarify that the credit-consuming call itself waits for confirmation.
- **notes:**
  - `source.json:54` declares `network: []` though the Class C skill calls Apollo's remote API via MCP (note Apollo's domain or MCP-mediated network for completeness).
  - `SKILL.md:16-20` examples include real people's names/email/LinkedIn URL (consider synthetic placeholders).
  - `SKILL.md:80` references an unbundled "sequence-load flow" (Step 5 properly asks user choice before creating contacts or loading sequences).
- **summary:** Lead-enrichment MCP workflow whose `LICENSE` has anomalous trailing text (`lines 205-212`) and whose Step 2 contradicts its own confirmation gate for `reveal_personal_emails` / credit spend.
