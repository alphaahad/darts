# Second review: `stage-launch`

- Reviewer: independent AI second review (`research` subagent, Chunk 9, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **SEE BELOW**

### `stage-launch`
- `risk_class_declared`: `C` | `risk_class_recommended`: `C`
- `verdict`: `REQUEST CHANGES`
- `files_read`: `source.json` (78L), `SKILL.md` (77L), `README.md` (26L), `LICENSE` (21L), `scripts/launch_script_writer.py` (114L), `scripts/payload_generator.py` (122L), `scripts/payload_validator.py` (168L)
- `blockers`:
  - `SKILL.md:46-50` (`SAFETY.md` R16/R21 & §5): Step 5 executes `./my-agent/launch.sh` (creating cloud environments/agents/sessions and sending kickoff events on the user's Anthropic account) with no explicit user confirmation gate, contradicting `source.json:60-62` (`"(after user confirms)"`). **Fix:** add an explicit confirmation requirement before running `launch.sh` (and include `"bash"`/`"curl"` in `executes_code` if agent-run).
  - `scripts/payload_validator.py:120` (`SAFETY.md` §8 F / key-leak safety): `if "$ANTHROPIC_API_KEY" in text and pat.pattern.startswith("x-api-key"): continue` skips the `x-api-key: sk-` check for the *entire file* if `"$ANTHROPIC_API_KEY"` appears anywhere in it. **Fix:** check per-line (or exclude only the exact templated header line `-H "x-api-key: $ANTHROPIC_API_KEY"`).
- `notes`: `scripts/launch_script_writer.py:30,91` honor `ANTHROPIC_BASE_URL` / `--base-url` without checking `https://` before sending `x-api-key`; `:70` does unescaped `sed` substitution on API-returned IDs; `:78` omits `-f` on kickoff `curl`. `scripts/payload_generator.py:98` `--sample` reads `parents[3]/assets/example-build-sheet.json` (outside skill folder, missing in Darts); `:28` defaults networking to `"unrestricted"`. `SKILL.md:51` and `README.md:26` reference missing files (`goal_state.py`, `cma-primitives.md`). `payload_validator.py:152` uses `tempfile.mkdtemp()` for `--sample`.
- `summary`: Well-scoped stdlib-only CMA payload generator/validator with BYOK design, but needs an explicit confirmation gate before launching cloud resources and a fix for the `key_leak` bypass in `payload_validator.py`.
