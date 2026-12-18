# Review checklist: `context-crusher`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/context-crusher`)
- **Content SHA-256:** `6cf11604e21fec082a8100ff26141ffc317c210dad08ae5fe765fd9db036d0ce`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** B
- **Category (final):** `data/scientist` (also: `engineering/ml-ai`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 3 of 3 in full

## Scan findings
- Hard failures: 0; findings: none.
- URL domains: github.com (credit link to the Headroom project in the skill text); mohitagw15856.github.io (author's promotional link (removed in this copy))

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content; no commands that run or destructive steps. |
| C. Code | Pass | `scripts/context_crush.py` read in full: stdlib only (argparse, json, re, sys); reads one user-named file or stdin; prints to stdout; no eval, no shell, no writes, no network. |
| D. Dependencies | N/A | Python standard library only; no installs. |
| E. Network | N/A | No runtime network use; listed domains are text links only. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection. |
| G. System integrity | Pass | No persistent changes, privilege elevation or agent-configuration edits. |
| H. Behaviour (Class B) | Pending | Not run. Sandbox: pending (sign-off prep). Second review: pending. |

## Credit (CREDITS.md section 13)
- Licence for the skill's own files: MIT - Pass
- SPDX identifier valid - Pass
- Hosting allowed (permissive) - Pass
- Authors credited: Mohit Aggarwal
- LICENSE verbatim; NOTICE: none present
- Source pinned to the exact reviewed commit - Pass
- Modifications recorded: yes (`CHANGES.md`)
- Labels: none

## Capability declaration
Runs `python3 scripts/context_crush.py` locally (stdlib only); reads the file or stdin it is given; writes nothing (stdout only); no network, credentials, installs or destructive actions.

## Modifications
Removed the closing 'Run this skill in your browser' promotional link (see `CHANGES.md`).

## Notes
Bundled Python script read in full: stdlib only, reads the file or stdin given, prints to stdout, writes nothing, no network calls. The github.com and mohitagw15856.github.io domains are documentation links only.

## Decision
**Prepared** - awaiting named human sign-off.
