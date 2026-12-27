# Changes from the original

**Skill:** `pptx`
**Original:** https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `scripts/office/soffice.py` | Hardened how the LibreOffice helper prepares its temporary support files | Security fix (SAFETY.md checklist C). Detail held back until the author has been told privately (SECURITY.md) | not yet |
| 2026-12-12 | `SKILL.md` | npm fallbacks pinned (`pptxgenjs@3.12.0`, `react-icons@5.4.0`, `react@18.3.1`, `react-dom@18.3.1`, `sharp@0.33.5`) and made subject to the user's approval; Python dependencies stated with exact versions; added the modification notice | R11, T11 | not yet |
| 2026-12-27 | `scripts/office/validators/base.py`, `scripts/office/validators/docx.py`, `scripts/office/validators/pptx.py`, `scripts/add_slide.py`, `source.json` | Hardened XML parser configuration in the OOXML validators; validated slide and layout filenames in `add_slide.py`; declared pinned Python packages (`defusedxml==0.7.1`, `lxml==5.3.0`, `python-pptx==1.0.2`, `Pillow==11.3.0`) in `source.json:installs_packages` | Security hardening (detail held back until the author has been told privately, SECURITY.md); §5 capability completeness | not yet |

Each changed text or code file starts with (or, in `SKILL.md`, has just below its front matter) a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

**Licence file:** the upstream `LICENSE.txt` is the Apache-2.0 text with its appendix copyright line left unfilled (`Copyright [yyyy] [name of copyright owner]`). It is kept exactly as published. The copyright holder is Anthropic, PBC.
**Versions:** exact versions were chosen offline during the first pass. Check them against OSV before sign-off.

