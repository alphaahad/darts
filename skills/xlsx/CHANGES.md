# Changes from the original

**Skill:** `xlsx`
**Original:** https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `scripts/office/soffice.py` | Hardened how the LibreOffice helper prepares its temporary support files | Security fix (SAFETY.md checklist C). Detail held back until the author has been told privately (SECURITY.md) | not yet |
| 2026-12-12 | `scripts/recalc.py` | LibreOffice's working copy now has every external relationship pointed at `about:blank` before it is opened, and a workbook that uses `WEBSERVICE()` is refused unless `--allow-web` is passed after the user agrees | Recalculating an untrusted workbook could contact outside hosts (R12, T6) | not yet |
| 2026-12-12 | `scripts/office/validate.py`, `scripts/office/validators/`, `scripts/office/helpers/`, `scripts/office/schemas/` (removed) | Removed the docx/pptx validators, pptx helpers and XSD schemas, which no xlsx script uses | Least privilege and reviewable size (SAFETY.md principle 3, R10) | not yet |
| 2026-12-12 | `SKILL.md` | pip fallback pinned (`openpyxl==3.1.5`, `pandas==2.2.3`, `markitdown==0.1.1`) and made subject to the user's approval; documented offline recalculation and `--allow-web`; added the modification notice | R11, R12 | not yet |

Each changed text or code file starts with (or, in `SKILL.md`, has just below its front matter) a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

**Licence file:** the upstream `LICENSE.txt` is the Apache-2.0 text with its appendix copyright line left unfilled (`Copyright [yyyy] [name of copyright owner]`). It is kept exactly as published. The copyright holder is Anthropic, PBC.
**Versions:** exact versions were chosen offline during the first pass. Check them against OSV before sign-off.

