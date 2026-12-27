# Second review: `agent-launcher-orchestrator`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `agent-launcher-orchestrator`
- **risk_class_declared:** C | **risk_class_recommended:** B (change — all 3 Python scripts are stdlib-only and offline; `SKILL.md:66-68` forbids API calls and only emits BYOK `curl` for the user to run, which does not count toward Class C per `SAFETY.md` §4)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `README.md` (34), `SKILL.md` (95), `source.json` (78), `scripts/goal_router.py` (171), `scripts/goal_state.py` (223), `scripts/loop_compiler.py` (184)
- **blockers:**
  1. `source.json:43,52-62` (`SAFETY.md` §4, §5) — risk class and capability declaration over-claim `risk_class: "C"`, `network: ["api.anthropic.com"]`, `credentials: ["ANTHROPIC_API_KEY"]`, and `destructive_actions: ["create, update, schedule or delete managed agents (after user confirms)"]`, contradicting `SKILL.md:66-68` (*"Never make API calls. Emit BYOK curl; the user runs it... No script in this plugin touches the network"*). **Fix:** set `risk_class: "B"`, `network: []`, `credentials: []`, `destructive_actions: []` (matching actual verified behavior).
  2. `source.json:41` vs `SKILL.md:19` (`CREDITS.md` §12) — `SKILL.md:19` says *"Inspired by Anthropic's `launch-your-agent` reference skill (Apache-2.0)"*, but `source.json.inspired_by` is `null`. **Fix:** populate `inspired_by` with Anthropic's `launch-your-agent` details and URL.
- **notes:**
  - `SKILL.md:21,58,72,80-89` and `README.md:31` contain dangling relative links (`../../references/cma-primitives.md`, `../../references/loops-and-workflows.md`) and references to unbundled sub-skills (`interview`, `stage-launch`, `grade-iterate`, `run-without-you`, `wrap-up`), `/cs-goal`, and `SessionStart` hook.
  - `scripts/goal_state.py:165` leaves a `tempfile.mkdtemp()` directory uncleaned in `--sample`; `goal_state.py:42,51`, `goal_router.py:70`, and `loop_compiler.py:117` omit `encoding="utf-8"`.
  - `source.json:4` description is truncated with `...`.
  - Code is clean stdlib Python (578 total lines); `loop_compiler.py:24-44` clamps `max_iterations` to `1..20`.
- **summary:** Clean offline stdlib Python orchestrator (578 LOC) with zero network or secret access; needs `source.json` aligned to Class B / empty network+credentials and `inspired_by` populated.
