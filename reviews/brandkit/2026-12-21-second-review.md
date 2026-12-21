# Second review: `brandkit`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `skills/brandkit/SKILL.md` | 46 | yes |
| `skills/brandkit/LICENSE` | 21 | yes |
| `skills/brandkit/source.json` | 81 | yes |

- Risk class: C (agree with `source.json`; conservative — the skill itself is instructions plus conditional pinned installs)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT, verbatim `LICENSE`, copyright matches `source.json`; pinned commit; `content_sha256` matches a fresh scan. Hidden-Unicode check clean (only `… → ≥`).
  - Content: instructions for generating a DTCG token system (primitive → semantic → component), light/dark, `theme.css`, and WCAG contrast checks. No instruction addressed to reviewers/models (R5), no override/hide/fetch-and-obey instructions, no hidden or encoded content.
  - Scanner hits explained (R11, `SKILL.md` lines 15–16): both `npx` invocations are pinned to exact versions (`ux-ui-agent-skills@3.1.1`, `skills@1.7.6`) and both are declared in `installs_packages`. No unpinned install. The install is stated as a requirement for the full kit, not as a mandatory step for the agent.
  - Good safety fallback: when the kit is missing (`KIT_MISSING`), the skill switches to "guidance-only mode", forbids stating any measured contrast/WCAG number, requires "not verified" placeholders, and names skipped gate scripts. This prevents fabricated accessibility claims.
  - External unreviewed content: when the kit IS installed, the skill reads and runs files outside its own folder (`${CLAUDE_SKILL_DIR}/../../../tokens`, `taste/*`, `.claude/rules/*`, and `scripts/validate_tokens.py`, `validate_contrast.py`, `validate_theme_refs.py`). Those files are not bundled or reviewed here; the capability declaration notes the external kit read. Recommend the human approver note on the skill page that these helper scripts are third-party and not reviewed by Darts, or formally review the pinned kit release.
  - `disable-model-invocation: true` and the ownership comment (lines 4–6) are benign metadata.
  - R23/R24: not regulated; no promotion inserted into output.
