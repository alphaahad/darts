# Review record: `rev-idapython`

- **Skill:** IDAPython / IDALib Script Reference (`rev-idapython`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/guocheng1378/android-reverse-skills @ `c285ea6d42e6bc58ab3793792c5253e4da501cf3` (path `rev-idapython`, retrieved 2026-12-19)
- **Licence:** none found - no `LICENSE` in the skill folder or at the repository root (GitHub API reports `license: null`)
- **Risk class if prepared:** B (it is a code-reference skill: IDAPython snippets, some of which patch debuggee memory or run `os.system`)
- **Verdict:** **Dropped**
- **Reason:** No licence means all rights reserved (CREDITS.md §2: "No licence - No: link only"). We may not host or redistribute it.
- **Files read:** `SKILL.md` (read as untrusted data).

## Notes

A long reference of IDA Pro / IDALib Python snippets: register and memory operations, decompiler API, obfuscation helpers, firmware helpers and batch decompilation. The scan flagged soft R11 items (`pip install .` for IDALib and an `os.system("python3 decompile.py ...")` example). The drop is purely licensing; if it is ever relicensed, those items would need review and a fix.

**Next step (if anyone wants it):** ask the author for a licence.
