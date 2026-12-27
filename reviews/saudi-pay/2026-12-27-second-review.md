# Second review: `saudi-pay`

- Reviewer: independent AI second review (`research` subagent, Chunk 8, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `saudi-pay`
- **risk_class_declared / risk_class_recommended:** `C` / `C`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (10 lines), `LICENSE` (21 lines), `SKILL.md` (292 lines), `source.json` (89 lines)
- **blockers:**
  - `SKILL.md:51,68,81,110,121,137,162,203,241,253` (§5 / inline CLI secrets): Every `curl` command passes API keys/tokens inline on argv (`-u "$MOYASAR_API_KEY:"`, `-H "Authorization: Bearer $TAP_SECRET_KEY"`, etc.), exposing credentials in process lists and shell history. Fix: use `curl --config -` / header via stdin or clearly mark snippets as reference examples rather than agent-executed shell commands.
  - `source.json:52` (§5): Declares `executes_code: false` while `SKILL.md:9` requires `commands: [curl]` and lines 50–260 direct live `curl` calls. Fix: set `executes_code: ["bash"]` (or `["curl"]`).
- **notes:** Darts' modification (`SKILL.md:23-25`, `CHANGES.md`) cleanly adds per-request explicit user confirmation and test-keys-only enforcement (`R21`), and moves PayTabs Profile ID out of env vars so each of the 6 declared HTTPS domains has 1 declared env var (§5 compliant). `secure.paytabs.sa` serves both test and live modes depending on key/profile (mitigated by test-key rule). `source.json` omits `review.reviewers`.
- **summary:** Strong payment confirmation and test-key guardrails across six Saudi gateways, but needs inline `curl` secret passing fixed and `executes_code` aligned with `curl` usage.
