# Second review: `scribe`

- Reviewer: independent AI second review (`research` subagent, Chunk 8, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `scribe`
- **risk_class_declared / risk_class_recommended:** `C` / `C`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (17 lines), `LICENSE` (212 lines), `RUNBOOK.md` (88 lines), `SKILL.md` (119 lines), `source.json` (83 lines), `concepts/auth-and-processing-modes.md` (95 lines), `examples/batch-webhook-pipeline.md` (65 lines), `examples/fast-mode-node.md` (64 lines), `references/api-reference.md` (126 lines), `references/environment-variables.md` (41 lines), `references/samples-validation.md` (45 lines), `references/versioning-and-drift.md` (56 lines), `scenarios/high-level-scenarios.md` (86 lines), `troubleshooting/common-drift-and-breaks.md` (134 lines)
- **blockers:**
  - `source.json:61-68` (§5 / `R13`): Declares 6 credential env vars (`ZOOM_API_KEY`, `ZOOM_API_SECRET`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`, `WEBHOOK_SECRET`) for 1 declared domain (`api.zoom.us`), exceeding §5's limit of maximum 1 user-supplied env var per declared service. Fix: either treat this strictly as a reference skill (`executes_code: false`, `credentials: []`, code snippets documented as user-app examples per `SAFETY.md` §4) or restructure/document an explicit exception and recommend pre-signed S3 URLs instead of forwarding AWS keys in the Zoom request payload.
  - `examples/batch-webhook-pipeline.md:18` (§5 / inline CLI secret): Passes `-H "Authorization: Bearer $TOKEN"` inline on the `curl` command line (`$TOKEN` also undeclared in `source.json`). Fix: read header via stdin/config file or label clearly as user-app documentation.
- **notes:** `LICENSE:205-212` contains stray trailing garbage text verbatim from upstream `anthropics/knowledge-work-plugins`. Hardening notes for user-app examples: `examples/fast-mode-node.md:11,51` uses `multer.memoryStorage()` with no `fileSize` limit and forwards `req.body.file` unvalidated; `examples/batch-webhook-pipeline.md:63` calls `crypto.timingSafeEqual` without a length check. `RUNBOOK.md:88` mentions upstream repo path `tools/zoom-crawler/raw-docs/...` (not an instruction). `SKILL.md:99` lists `DELETE /aiservices/scribe/jobs/{jobId}` in an endpoint table without a confirmation note. `source.json` omits `review.reviewers`.
- **summary:** Accurate Zoom Scribe reference docs with clean `R9` cleanup, but `source.json` declares 6 env vars for 1 service (§5/`R13`) and includes an inline bearer-token `curl` example; clarify as reference-only or remediate declarations.
