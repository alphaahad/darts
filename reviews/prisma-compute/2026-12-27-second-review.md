# Second review: `prisma-compute`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `prisma-compute`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (175), `source.json` (81), `references/app-composer-setup.md` (189), `references/app-framework-builds.md` (75), `references/automation-create-prisma.md` (89), `references/automation-rest-api.md` (99), `references/cli-command-map.md` (137), `references/debug-deploy-failures.md` (121), `references/deploy-cli-and-ci.md` (138), `references/deploy-existing-app.md` (159), `references/deploy-on-push.md` (101), `references/ops-services-and-config.md` (148), `references/runtime-requirements.md` (101)
- **blockers:**
  - `SKILL.md:46,78,136-137`, `references/app-composer-setup.md:20-21`, `references/cli-command-map.md:20`, `references/automation-create-prisma.md:18,47,79` + `source.json:61` (`R11`): Unpinned `npm install @prisma/composer @prisma/composer-prisma-cloud`, `npm install -D prisma`, `npx @prisma/cli@latest`, `npx create-prisma@latest`, and `npx skills add prisma/skills --skill prisma-compute` while `source.json` declares `installs_packages: []`. **Fix:** Pin example versions (or consistently require `--save-exact` and user confirmation, matching `SKILL.md:134`) and update `source.json`.
  - `source.json:50,55-60` (§5 / `R12` / `R13`): Declares `executes_code: false`, `network: ["api.prisma.io"]`, `credentials: ["PRISMA_SERVICE_TOKEN"]`, omitting CLI execution (`npx`/`npm`/`bun`/`curl`), `PRISMA_WORKSPACE_ID` (non-secret required companion env var), and additional contacted hosts (`switchboard.<region>.prisma.build`, `*.prisma.build`, `npmjs.com`, `github.com`). **Fix:** Update `source.json` capability declarations accurately.
- **notes:**
  - `SKILL.md:23` notes `npx prisma skills sync` writes to `.claude/skills`, `.cursor/skills`, `.agents/skills`, `.devin/skills`, and `npx prisma init` adds a `postinstall` hook (`R14` caution: confirm with user before running).
  - `SKILL.md:123,175` & `references/debug-deploy-failures.md:106` mention `npx prisma feedback "<message>"` (sends CLI/Node/OS info, optional email); recommend confirming with user before sending.
  - Strong safety practices elsewhere: exact `--confirm <token>` consent docs, explicit confirmation for prod deploys/`destroy`/pushes/`--deploy`, and `.env` redaction (`debug-deploy-failures.md:21`). `verified-creator` label is accurate.
- **summary:** Official Prisma Compute deployment skill with strong consent-token and secret-redaction discipline, needing `R11` pinning cleanup and more accurate `source.json` capability declarations.
