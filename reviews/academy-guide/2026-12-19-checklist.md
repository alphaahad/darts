# Review checklist: `academy-guide`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/skills @ `c82f95bc9d46711013adb11f692bcd915f559ce0` (path `skills/academy-guide`)
- **Content SHA-256:** `61aa370dc88ccef0a3fb0516bc5e025c3ce17627cfa8ee31d84e10d16941d991` (from the automated scan; unchanged by the copy)
- **Licence:** Apache-2.0 (`LICENSE.txt`, copied verbatim; no NOTICE upstream)
- **Labels:** verified-creator
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE.txt` | 11345 bytes | yes |
| `SKILL.md` | 7755 bytes | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `academy.claude.com` (the Academy catalog JSON the skill instructs the agent to fetch once per conversation, plus hub links - the declared network capability); `www.apache.org` (appears only inside the Apache-2.0 licence text)
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | Pass | Only academy.claude.com, declared and needed for the task; HTTPS; public catalog, no credentials; no telemetry. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `none`, write `none` - network `["academy.claude.com"]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`everyday/learning` (also: `everyday/digital-help`)

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

Anthropic-published (labels: verified-creator). The skill instructs the agent to fetch the Academy catalog JSON once per conversation from academy.claude.com when it can; that is the only network use, it is declared, and the catalog is explicitly treated as data, not instructions. No credentials; catalog is public. Apache-2.0: LICENSE.txt copied verbatim, no NOTICE file upstream, unmodified so no change notices needed.

**Sandbox: pending (sign-off prep). Second review: pending.**
