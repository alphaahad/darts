# Second review: `virtual-agent`

- Reviewer: independent AI second review (`research` subagent, Chunk 10, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `virtual-agent`
- **risk_class_declared:** C | **risk_class_recommended:** A or C (conservative C acceptable; `us01ccistatic.zoom.us` only appears in an illustrative HTML embed snippet for the user's own app)
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `CHANGES.md` (14), `LICENSE` (212), `RUNBOOK.md` (31), `SKILL.md` (75), `source.json` (74), `android/SKILL.md` (43), `android/concepts/webview-lifecycle.md` (9), `android/examples/js-bridge-patterns.md` (37), `android/references/android-reference-map.md` (14), `android/troubleshooting/common-issues.md` (21), `concepts/architecture-and-lifecycle.md` (27), `ios/SKILL.md` (43), `ios/concepts/webview-lifecycle.md` (9), `ios/examples/js-bridge-patterns.md` (32), `ios/references/ios-reference-map.md` (14), `ios/troubleshooting/common-issues.md` (20), `references/environment-variables.md` (22), `references/samples-validation.md` (22), `references/versioning-and-drift.md` (21), `scenarios/high-level-scenarios.md` (30), `troubleshooting/common-drift-and-breaks.md` (40), `web/SKILL.md` (41), `web/concepts/lifecycle-and-events.md` (30), `web/examples/campaign-and-entry-patterns.md` (37), `web/references/web-reference-map.md` (14), `web/troubleshooting/common-issues.md` (21)
- **blockers:** none
- **notes:**
  - `LICENSE:205-212`: contains garbled trailing text after the Apache-2.0 appendix (`Syntax-file, code seperations... Packeted-User-Relations...`). Identical artifact appears in `watchlist/LICENSE`, `whiteboard/LICENSE`, and `zoom-mcp/LICENSE` from upstream `anthropics/knowledge-work-plugins`. Contains no instructions or injection.
  - `references/environment-variables.md`: lists app-side Zoom env vars (`ZVA_API_KEY`, `ZOOM_CLIENT_SECRET`, etc.) as documentation only, not agent-read credentials.
  - `SKILL.md:11` (and platform `SKILL.md` headers): generic "promotional or dangling external references" banner vs `CHANGES.md` (R9 link stripping only).
  - `RUNBOOK.md:11`: advises allowing wasm/websocket in CSP — note keeping CSP directives narrowly scoped to Zoom hosts.
- **summary:** Read-only architecture and integration reference for Zoom Virtual Agent web/Android/iOS embeds. No executable code or agent-side credential access; only upstream `LICENSE` junk-text hygiene note.
