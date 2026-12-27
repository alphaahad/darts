# Changes from the original

**Skill:** `docx`
**Original:** https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/docx @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `scripts/office/soffice.py` | Hardened how the LibreOffice helper prepares its temporary support files | Security fix (SAFETY.md checklist C). Detail held back until the author has been told privately (SECURITY.md) | not yet |
| 2026-12-12 | `scripts/accept_changes.py` | The LibreOffice profile used for the macro is now private to each run; a LibreOffice timeout is now reported as an error instead of as success | Security hardening (detail held back until the author has been told privately, SECURITY.md); errors must fail honestly (checklist C, R19) | not yet |
| 2026-12-12 | `SKILL.md` | npm fallback pinned to `docx@9.0.2` and made subject to the user's approval; Python dependencies of the bundled scripts stated with exact versions (`defusedxml==0.7.1`, `lxml==5.3.0`); added a note to pass `--output` so the user's original is not overwritten unless they asked; added the modification notice | R11, T11; R16 (overwrite by default) | not yet |
| 2026-12-27 | `scripts/office/validators/base.py`, `scripts/office/validators/docx.py`, `scripts/office/validators/pptx.py`, `source.json` | Hardened XML parser configuration in the OOXML validators; declared pinned Python packages (`defusedxml==0.7.1`, `lxml==5.3.0`) in `source.json:installs_packages` | Security hardening (detail held back until the author has been told privately, SECURITY.md); §5 capability completeness | not yet |

Each changed text or code file starts with (or, in `SKILL.md`, has just below its front matter) a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

**Licence file:** the upstream `LICENSE.txt` is the Apache-2.0 text with its appendix copyright line left unfilled (`Copyright [yyyy] [name of copyright owner]`). It is kept exactly as published. The copyright holder is Anthropic, PBC.
**Versions:** exact versions were chosen offline during the first pass. Check them against OSV before sign-off.

