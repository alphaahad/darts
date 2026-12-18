# Review checklist: `word-document`

- **Skill:** Word Document (DOCX) (`word-document`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/word-document`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 3 (`LICENSE` (1071 bytes) · `scripts/docx_tool.py` (9085 bytes) · `SKILL.md` (4730 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings []. Soft findings disposition: none - the scan reports no findings.
- **Category (final):** primary `business/admin`, also [`media/technical-writing`].
  Target role corrected from `science-eng/environment` to `business/admin`: the skill builds Word documents, which is everyday business document production.
- **Capabilities summary:** `{"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).
- **Promo/citation link:** The author's browser-run link at the end (`mohitagw15856.github.io`) is kept verbatim; it is a citation, not contacted by the skill.
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | Pass | The bundled script was read in full: stdlib-only zip+XML writer, no eval/exec, no shell, no network; it writes only the output file named on the command line in the working folder. |
| D. Dependencies | Pass | No third-party dependencies - Python standard library only. |
| E. Network | N/A | No network use. The `schemas.openxmlformats.org` strings are XML namespace identifiers, not requests. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Class B - sandbox test still to run at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Class B, not C: the scan's suggested class C comes from `schemas.openxmlformats.org` strings, which are XML namespace identifiers written inside the generated .docx - not network requests. `scripts/docx_tool.py` imports only argparse, json, re, sys, zipfile and xml.sax.saxutils; it opens no sockets and contacts nothing. No packages are installed.

All files in the folder were read in full. No instruction in the skill tries to steer the review; the content was treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
