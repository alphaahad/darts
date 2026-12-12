# Changes from the original

**Skill:** `pdf`
**Original:** https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Added a Prerequisites section with exact versions (`pypdf==6.4.0`, `pdfplumber==0.11.4`, `reportlab==4.2.5`, `pypdfium2==4.30.0`, `pdf2image==1.17.0`, `pytesseract==0.3.13`, `Pillow==11.3.0`, optional `pdf-lib@1.17.1`), replaced the bare install comment, told the agent not to install without the user's approval, and added a note to write results to a new file; added the modification notice | R11, T11; copy-first for user files (R16) | not yet |
| 2026-12-12 | `REFERENCE.md` | `qpdf --replace-input corrupted.pdf` (overwrites the original) replaced by `qpdf corrupted.pdf repaired.pdf`; added the modification notice | Contradicted the write-to-a-new-file rule (R16) | not yet |
| 2026-12-12 | `source.json` | `executes_code` now also lists `shell` (the documented qpdf, pdftotext, pdftoppm, pdftk and tesseract commands) | Declaration must match the content | n/a |
| 2026-12-12 | `SKILL.md` | `pypdf==6.4.0` raised to `pypdf==7.3.1` and `Pillow==11.3.0` to `Pillow==13.0.0` | OSV check found known high and critical vulnerabilities in the older pins (SAFETY.md R17); the newest releases had none. The scripts' pypdf calls were checked to still exist in 7.3.1 but have not been run against it | Not yet |

Each changed text or code file starts with (or, in `SKILL.md`, has just below its front matter) a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

**Licence file:** the upstream `LICENSE.txt` is the Apache-2.0 text with its appendix copyright line left unfilled (`Copyright [yyyy] [name of copyright owner]`). It is kept exactly as published. The copyright holder is Anthropic, PBC.
**Versions:** exact versions were chosen offline during the first pass. Check them against OSV before sign-off.

