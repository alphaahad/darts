# Second review: `linux`

- Reviewer: independent AI second review (`research` subagent, Chunk 5, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `linux`
- **risk_class_declared / recommended:** `C` / `C`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (15), `LICENSE` (212), `RUNBOOK.md` (64), `SKILL.md` (431), `linux.md` (365), `meeting-sdk-bot.md` (827), `source.json` (79), `concepts/high-level-scenarios.md` (406), `references/linux-reference.md` (716)
- **blockers:**
  - `references/linux-reference.md:454-455` — **HTTPS-only / R17 / R15 hygiene**: Instructs running `wget http://security.ubuntu.com/ubuntu/pool/main/o/openssl/libssl1.1_1.1.1f-1ubuntu2.20_amd64.deb` (plain HTTP, no checksum/signature verification) followed by `sudo dpkg -i` of an EOL, CVE-affected OpenSSL 1.1.1f package from 2020. **Fix:** Remove the plain-HTTP `libssl1.1_1.1.1f` download/install snippet and direct users to use a supported Ubuntu release or a Zoom SDK build compatible with OpenSSL 3.
- **notes:** `meeting-sdk-bot.md:827` retains a stray relative path `../../rtms/examples/rtms-bot.md` (plain text, though `CHANGES.md:14` claimed it was replaced). `meeting-sdk-bot.md:194,217,523` show inline `Authorization: Bearer YOUR_ACCESS_TOKEN` placeholders in user-app curl examples (prefer env var + stdin). `SKILL.md:135-145` lists unpinned `apt-get`/`yum` packages without repeating the user-only admin warning from `references/linux-reference.md:7`. `RUNBOOK.md:63-64` mentions unbundled `raw-docs/...`. `LICENSE:205-212` contains stray trailing garbage copied verbatim from Anthropic's upstream `LICENSE`. `meeting-sdk-bot.md:17` mentions invisible RTMS bots (note participant consent for recording).
- **summary:** Extensive C++ Zoom Meeting SDK Linux documentation; generally safe reference material, but needs the plain-HTTP `wget` + `sudo dpkg -i` of EOL `libssl1.1_1.1.1f` removed before approval.
