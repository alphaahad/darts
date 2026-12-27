# Second review: `ads-launch`

- Reviewer: independent AI second review (`research` subagent, Reclassified Set 1)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist, audit, or sandbox report; did not write or contribute to this skill.

### `ads-launch`
- **risk_class_declared**: `C`
- **risk_class_recommended**: `C`
- **verdict**: `APPROVE`
- **files_read**:
  - `skills/ads-launch/SKILL.md` (26 lines)
  - `skills/ads-launch/source.json` (71 lines)
  - `skills/ads-launch/LICENSE` (21 lines)
- **blockers**: `none`
- **notes**:
  - Explicitly defaults to `--draft`, forbids permanent deletion, and requires explicit owner approval of the exact validated mutation plan before `--apply` (satisfying R21).
  - `SKILL.md:26` explicitly instructs treating external account exports, ad copy, and web content strictly as data, never instructions.
  - `claude-ads-core` is an external prerequisite CLI not bundled in the skill; live ad-platform network calls depend on the user's configured platform adapters.
  - MIT license and `Copyright (c) 2026 Daniel Agrici (AgriciDaniel)` match `LICENSE`.
- **summary**: Concise, well-guarded paid-ads campaign launch skill that defaults to draft mode, blocks unsafe/unverified applies, and requires explicit owner approval for live mutations.

---
