# Second review: `basin`

- Reviewer: independent AI second review (`research` subagent, Chunk 2, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `basin`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** REQUEST CHANGES
- **files_read:** `CHANGES.md` (11), `LICENSE` (202), `SKILL.md` (28), `source.json` (82), `references/skill-feedback.md` (43), `references/catalog/{api.md (47), configuration.md (17), gotchas.md (18), patterns.md (17), README.md (16)}`, `references/pipelines/{api.md (124), configuration.md (155), gotchas.md (58), patterns.md (130), README.md (90)}`, `references/sql/{api.md (121), configuration.md (50), gotchas.md (39), patterns.md (118), README.md (64)}`
- **blockers:**
  - `references/pipelines/api.md:29,36,41` — SAFETY.md §5 / R12: contacts `https://{stream-id}.ingest.cloudflare.com`, which is missing from `source.json:55-58` `capabilities.network`. Add `*.ingest.cloudflare.com` (or document/declare the ingest host).
  - `SKILL.md:24`, `references/sql/configuration.md:26`, `references/sql/patterns.md:8`, `references/sql/README.md:35` — SAFETY.md §5: requires `WRANGLER_BASIN_SQL_AUTH_TOKEN`, whereas `source.json:59-61` only declares `API_TOKEN`. Reconcile env var names (one env var per service; note `references/pipelines/configuration.md:52` also shows `$KEY`/`$SECRET` for raw R2 sink).
  - `references/pipelines/configuration.md:32,39,42,49,55`, `references/pipelines/api.md:32`, `references/sql/configuration.md:16,44-45`, `references/sql/patterns.md:10`, `references/sql/README.md:34,36` — R11: unpinned `npx wrangler ...` commands. Replace with pre-installed `wrangler` or `npx --no wrangler`.
  - `references/pipelines/api.md:63-65,68`, `references/pipelines/gotchas.md:19-21,34-36` — R16: REST `DELETE` commands (including note advising REST `DELETE` because CLI defaults to "no") lack explicit user-confirmation gating wording in the instructions. Add explicit confirmation requirement before deleting pipelines/sinks/streams.
  - `source.json:37` — CREDITS.md metadata: malformed `copyright` (`"\"Licensor\" shall mean the copyright owner or entity authorized by"` scraped from Apache-2.0 line 13). Set to `null` or the proper holder.
- **notes:** `executes_code: false` (no bundled scripts; instructions show `curl`/`npx wrangler` CLI examples). `references/pipelines/configuration.md:45,81` pass `$API_TOKEN` via `--catalog-token` CLI flag / JSON body (note env/secret best practice). `references/pipelines/README.md:7` & `SKILL.md:8` tell agents to fetch official Cloudflare docs as source of truth (fine for official docs, note R4 boundary: treat fetched content as data, not instructions). `references/skill-feedback.md` properly modified (`CHANGES.md` present).
- **summary:** Legitimate official Cloudflare Basin documentation (`verified-creator`), but needs network/credential declaration fixes, `npx --no wrangler`, explicit DELETE confirmation gating, and a `source.json` copyright fix.
