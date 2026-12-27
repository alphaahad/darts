# Second review: `messaging-the-human`

- Reviewer: independent AI second review (`research` subagent, Chunk 5, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `messaging-the-human`
- **risk_class_declared / recommended:** `C` / `C`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (190), `SKILL.md` (267), `source.json` (71)
- **blockers:**
  - `source.json:48` — **SAFETY.md §5 (`executes_code` mismatch)**: Declares `executes_code: false`, contradicting `SKILL.md:38-42,99-103,122-133,187-193,226-228`, which instruct the agent to run the `rig` CLI. **Fix:** Set `capabilities.executes_code` to `["rig"]` (or `["bash"]`).
- **notes:** `source.json:37` has `copyright: null`, but `LICENSE:178` contains `Copyright 2026 Mike Schwarz` (`CREDITS.md` §12). `R21` note: `participants` includes shared channels (`SKILL.md:44`), so posting updates/decisions to shared external Slack channels should stay gated by explicit user/policy confirmation; `SKILL.md:122-136` (`rig gateway human mode decide`) allows acting inside a pre-configured "decision room" (excludes approvals/permissions, noted for maintainer awareness). Strong prompt-injection separation (`SKILL.md:48,51-54`) and consent handling (`SKILL.md:241`).
- **summary:** Thoughtfully designed OpenRig human-gateway messaging skill with strong consent and policy-separation rules, blocked by `source.json` declaring `executes_code: false` despite invoking the `rig` CLI.
