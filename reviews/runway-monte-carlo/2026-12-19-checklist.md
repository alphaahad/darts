# Review checklist: `runway-monte-carlo`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/runway-monte-carlo`)
- **Content SHA-256:** `38e6ad1727d80bd4e8603bc14bab8c7632adbe3a2ff082d69834303b453e48c5` (from the automated scan; unchanged by the copy)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4046 bytes | yes |
| `scripts/runway_sim.py` | 8971 bytes | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `mohitagw15856.github.io` (text link at the end of SKILL.md to the author's browser viewer - not a runtime call); `schemas.openxmlformats.org` (XML namespace strings in the xlsx writer - not network calls)
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | Pass | scripts/runway_sim.py read in full: stdlib only, no dynamic execution, no network, writes only the requested .xlsx. |
| D. Dependencies | Pass | None beyond the Python standard library. |
| E. Network | N/A | No network; the script is local and stdlib-only. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: ["python"]` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`finance/fpa` (also: `business/founder`, `data/spreadsheets`)

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

Class B: one bundled stdlib-only Python script (scripts/runway_sim.py, 159 lines), read in full. It uses argparse/json/random/zipfile only, performs no network access and writes only the .xlsx path the user passes; the openxmlformats.org strings are XML namespaces, not calls. Dependencies: none (stdlib). Sandbox: pending (sign-off prep). Second review: pending.

**Sandbox: pending (sign-off prep). Second review: pending.**
