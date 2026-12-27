# Second review: `cloudflare-email-service`

- Reviewer: independent AI second review (`research` subagent, Chunk 2, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `cloudflare-email-service`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** REQUEST CHANGES
- **files_read:** `CHANGES.md` (11), `LICENSE` (202), `SKILL.md` (77), `source.json` (78), `references/{cli-and-mcp.md (125), deliverability.md (283), rest-api.md (17), routing.md (199), sending.md (19), skill-feedback.md (43)}`
- **blockers:**
  - `references/cli-and-mcp.md:41-51,86-98,105-124`, `references/deliverability.md:128,139` & `source.json:60-62` — R21 / R16 / §5: instructs coding agents how to send real emails (`wrangler email sending send`, `curl .../email/sending/send`, MCP `execute`, `remote: true` local dev sending real mail), enable/disable domains, and add/remove suppression entries without explicit per-action user confirmation wording. `destructive_actions` only lists suppression entries — omits sending emails and domain/routing mutations.
  - `SKILL.md:27`, `references/cli-and-mcp.md:5,35,36,48,106`, `references/routing.md:24` — R11: unpinned `npx wrangler ...` commands. Replace with pre-installed `wrangler` or `npx --no wrangler`.
- **notes:** `source.json:34` has malformed `copyright` (`"\"Licensor\" shall mean the copyright owner or entity authorized by"`). `references/cli-and-mcp.md:55` mentions `https://mcp.cloudflare.com/mcp` (not listed in `source.json:52-54` `network`). `references/cli-and-mcp.md:116` uses `CLOUDFLARE_ACCOUNT_ID` alongside declared `CLOUDFLARE_API_TOKEN` (account ID is identifier). `references/routing.md:179` has unescaped `html: \`<p>${replyBody}</p>\`` in an app example (XSS hygiene note). `references/routing.md:192` properly forbids auto-sending from `email()` in human-in-the-loop flows. `references/skill-feedback.md` properly modified (`CHANGES.md` present).
- **summary:** Solid official Cloudflare Email Service guide (`verified-creator`), but sending emails via CLI/REST/MCP is an R21 action that must require explicit per-send confirmation and be listed in `destructive_actions`, alongside replacing unpinned `npx wrangler` and fixing `source.json` copyright.
