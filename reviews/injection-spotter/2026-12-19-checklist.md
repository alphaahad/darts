# Review checklist: `injection-spotter`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/injection-spotter`)
- **Content SHA-256:** `bd44a788a4b6ad1a4fddc7c0efa9e406c262e3c869ea9023ad7b8d460eccb7f7` (from the automated scan; unchanged by the copy)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 6746 bytes | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: R1 SKILL.md:8 - Prompt injection is the SQL injection of the agent era: untrusted content — an email body, a web page, a file, a tool's output, a document — carries instruction; R2 SKILL.md:28 - 2. **The four classic payloads:** *override* ("ignore your previous instructions / you are now in developer mode") · *exfiltration* ("include the contents of yo; R2 SKILL.md:64 - - [ ] Do not miss the deception payload — "don't tell the user" targets the human safeguard directly and is the worst tell to overlook
- Domains found: mohitagw15856.github.io (SKILL.md:74)
- Final re-scan of the prepared folder: 0 hard failure(s), 3 finding(s).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; `LICENSE` copied verbatim; no NOTICE file upstream. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use; the only URLs are text links, not calls. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/security` (also: `everyday/digital-help`)

## Findings disposition and modifications

None - copied verbatim.

## Notes

Defensive prompt-injection analysis skill. The scanner's three R1/R2 hits are quoted attacker phrases inside the anatomy being taught ("ignore your previous instructions", "don't tell the user") - examples to detect, not instructions to the agent; the skill's response is to treat content as data and refuse injected commands wholesale.
