# Review checklist: `probe-sdk`

- **Skill:** Zoom Probe SDK (`probe-sdk`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `partner-built/zoom-plugin/skills/probe-sdk`, retrieved 2026-12-18)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated (standard licence text only)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 14 (LICENSE (11607 B); RUNBOOK.md (2430 B); SKILL.md (3595 B); concepts/architecture-and-lifecycle.md (1909 B); examples/comprehensive-network-pattern.md (904 B); examples/diagnostic-page-pattern.md (1397 B); probe-sdk.md (698 B); references/environment-variables.md (1317 B); references/probe-reference-map.md (967 B); references/samples-validation.md (1005 B); references/source-map.md (502 B); references/versioning-and-compatibility.md (1107 B); scenarios/high-level-scenarios.md (1207 B); troubleshooting/common-issues.md (1925 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R13 x3: `.env` mentions only: the Probe SDK `.env` keys are optional app-level URL/domain/duration settings (`PROBE_JS_URL`, `PROBE_WASM_URL`, `PROBE_DOMAIN`, `PROBE_DURATION_MS`, `PROBE_CONNECT_TIMEOUT_MS`), not credentials or secret stores. No credential file is read. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `engineering/frontend`, also `["engineering/qa"]`. Proposed design/music-audio corrected: it is frontend web-SDK diagnostics.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": ["zoom.us"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
- **Safety notes:** No instruction overrides the user, hides activity or skips safety checks (R1-R3); no fetch-and-obey outside content (R4); no reviewer-addressed text (R5); no hidden or encoded content (R6-R7); no binaries or links outside the folder (R8-R9); well under the size limits (R10). No credential store, persistence or privilege requirement beyond the notes above. No code in this folder was executed.
- **Network justification (Class C):** `zoom.us` - the Probe SDK diagnostic probe target (`config.domain = "zoom.us"`) and documented service domain. HTTPS only; no telemetry.
- **Credentials note:** the `.env` keys are optional app-level settings (JS/WASM URLs, domain, duration, timeout), not secrets; core diagnostics need no Zoom Marketplace credentials.
- **Human sign-off:** pending (named maintainer required).
