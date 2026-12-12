# Review record: pdf

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (Class B; minor).

Checked:
- The only upstream change is the Prerequisites section plus the write-to-new-file note, as CHANGES.md says.
- "node" in `executes_code` is justified by the pdf-lib and PDF.js examples in REFERENCE.md.
- The sandbox tested only check_bounding_boxes.

Blockers: none.

Proposed changes:
1. `REFERENCE.md` line 587: `qpdf --replace-input corrupted.pdf` overwrites the user's original, which contradicts the SKILL.md rule to write to a new file. Replace it with `qpdf corrupted.pdf repaired.pdf`. Reason: R16, copy first.
2. `source.json` `executes_code`: SKILL.md and REFERENCE.md use the command-line tools qpdf, pdftotext, pdftoppm, pdftk and tesseract. Add "shell" (or the tool names) so the declaration matches the content.
3. Optional: `installs_packages` is `[]` while the pinned packages are user prerequisites. This is consistent with "does not install anything itself". Leave as is, and confirm that the site shows the prerequisites.

Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class B: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/pdf/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
