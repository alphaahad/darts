# Review checklist: `cohort-curve-model`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (skills/cohort-curve-model)
- **Content SHA-256:** `3c3dc7bd28130f0a295e89d7127090ab7ffed2fe94d494d06c9ea831c4f8c5a6`
- **Risk class:** B
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 59 | yes |
| `scripts/cohort_model.py` | 177 | yes |

## Automated scan

| Check | Result | Note |
|---|---|---|
| File inventory | Pass | 3 files (2 text + 1 Python script); no binaries, archives or symlinks |
| Hidden Unicode | Pass | none |
| Encoded / high-entropy content | Pass | none |
| Injection patterns | Pass | no R1-R5 hits |
| Hidden markup | Pass | none |
| Secrets | Pass | none seen in the full read |
| Static analysis | Pass - 177-line stdlib-only script read in full: argparse/json/math/zipfile, no eval/exec/subprocess, no dynamic import, bounded loops; writes only the named output .xlsx. |
| Dependency vulnerabilities | N/A - Python standard library only; no third-party packages. |
| URLs and domains | Pass | `schemas.openxmlformats.org` - XML namespace identifiers written into the generated .xlsx, never contacted; `mohitagw15856.github.io` - the author's browser-playground link at the end of SKILL.md. |
| Shell patterns | Pass - no shell patterns. |

## Findings disposition

- None from the scanner (0 hard failures, 0 soft findings).
- Scan suggested minimum class C because a code file plus OOXML namespace strings (`schemas.openxmlformats.org`) were present. The namespace URLs are data written into the workbook, not network calls, so the final class is B (local code).

## Safety checklist (SAFETY.md §8)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | pinned commit `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, author credited, MIT allows redistribution |
| B. Instructions | Pass | description matches behaviour; no override/hide/skip-safety, fetch-and-obey or reviewer-addressed text; no hidden content |
| C. Code | Pass - the one bundled script was read in full; it runs local arithmetic and writes the named .xlsx. |
| D. Dependencies | N/A - Python standard library only; no third-party packages. |
| E. Network | N/A - no network use |
| F. Credentials and personal data | Pass | no credential-store access; no personal data collected beyond the task |
| G. System integrity | Pass | no persistent changes, privilege elevation or agent-config changes |
| H. Behaviour | Pending - Class B; sandbox not yet run (sign-off prep). |

## Sandbox and second review

Sandbox: pending (sign-off prep). Second review: pending.

## Capability declaration

`executes_code` ["python"]; filesystem read `working-folder`, write `working-folder`; `network` []; `credentials` []; `installs_packages` []; `persistent_changes` false; `destructive_actions` [].

## Primary role

`data/analyst` - checked against `taxonomy/taxonomy.json` and fits the content.

## Modifications

None - copied verbatim; the content hash matches the automated scan.

## Verdict

**Prepared** - awaiting named human sign-off.
