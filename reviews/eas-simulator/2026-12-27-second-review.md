# Second review: `eas-simulator`

- Reviewer: independent AI second review (`research` subagent, Chunk 3, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### 12. `eas-simulator`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (81 lines), `SKILL.md` (200 lines), `CHANGES.md` (17 lines), `LICENSE` (21 lines), `agents/openai.yaml` (4 lines), `references/commands.md` (31 lines), `references/controllers.md` (158 lines), `references/devices.md` (18 lines), `references/logs-and-crashes.md` (195 lines), `references/network-requests.md` (107 lines), `references/run-your-app.md` (252 lines), `references/session-names.md` (24 lines), `references/simulator-actions.md` (24 lines), `references/troubleshooting.md` (62 lines)
- **blockers:**
  - `source.json:49` (`SAFETY.md` §5): `capabilities.executes_code` is `false`, while the skill instructs running `npx` (`eas-cli`, `agent-device`, `@expo/agent-cli`), `bash`/`sh`, `node`, `curl`, and optional local tools (`xcodebuild`, `pod`, `argent`, `ffmpeg`). **Fix:** Update `executes_code` (at minimum `["bash", "npx", "node", "curl"]`).
  - `source.json:54-60` (`SAFETY.md` §5, `R12`/`R13`): Declares `credentials: ["ARGENT_AUTH_TOKEN"]` but omits `EXPO_TOKEN` (`SKILL.md:34`, `references/devices.md:14`, `references/troubleshooting.md:13`), and declares only `api.expo.dev` / `expo.dev` while omitting Mode C tunnel hosts (`on.expo.app`, `exp.direct` / ngrok) and local `127.0.0.1:4040` (`references/run-your-app.md:167,249-250`). **Fix:** Add `EXPO_TOKEN` to `credentials` and declare/document the tunnel domains.
  - `SKILL.md:29` vs `source.json:64` (`SAFETY.md` `R16`/`R21`): `source.json:64` states sessions start/stop "after user confirms", yet `SKILL.md:29` tells the agent to start a new paid session without an explicit confirmation gate (likewise for `eas-cli build` in `references/run-your-app.md:129`). **Fix:** Add an explicit confirmation requirement before `simulator:start` and `eas-cli build`.
  - `references/troubleshooting.md:29` & `SKILL.md:5` (`SAFETY.md` `R11`): Leftover `agent-device@latest` in `troubleshooting.md:29`, and `SKILL.md:5` `allowed-tools` retains broad `Bash(npx *eas-cli@*), Bash(npx *agent-device@*)` matching `@latest`. **Fix:** Replace `agent-device@latest` with `npx --no agent-device` and tighten `allowed-tools` to `npx --no`.
- **notes:**
  - Strong security practices throughout: refuses `--public-link` (`SKILL.md:95`), anti-indirect-injection rule for device output (`SKILL.md:173`), `curl -K -` stdin URL passing (`logs-and-crashes.md:123`, `controllers.md:75-76`), Mode C tunnel exposure warning (`run-your-app.md:234-242`), gated `argent` global install/MCP edit (`controllers.md:127-130`), gated `feedback` (`SKILL.md:198-200`).
  - `references/controllers.md:136` passes `"$ARGENT_AUTH_TOKEN"` via CLI arg to `argent link` (visible in `ps` during execution).
  - `references/run-your-app.md:230` references unbundled `../../expo-overview/references/launch-without-dev-menu.md`; `source.json:4` description is truncated; `SKILL.md:8` says "Modified by Skilling"; `CHANGES.md:4` duplicates commit SHA.
- **summary:** Thorough, security-conscious Expo Simulators skill, blocked by undeclared `executes_code`/`EXPO_TOKEN`/tunnel hosts, missing confirmation gate for paid session starts/builds, and a leftover `@latest` reference/pattern.
