# Second review: `zoomeye-org-search`

- Reviewer: independent AI second review (`research` subagent, Chunk 10, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `zoomeye-org-search`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (492), `source.json` (70)
- **blockers:**
  - `SKILL.md:53` & `source.json:56` — **R11 / §5**: Instructs unpinned `pip3 install zoomeye`, while `source.json:56` declares `installs_packages: []`. **Fix:** Pin exact `zoomeye==<version>` and declare it in `source.json:installs_packages`.
  - `SKILL.md:43,62-71,90-91,111,463,489` & `source.json:55,57` — **R13 / R14 / §5**: Asks the user to paste their permanent non-expiring ZoomEye API key into chat (`把 API-KEY 发给我，我帮你执行初始化`), passes it inline on the CLI (`zoomeye init -apikey "<用户提供的APIKEY>"`), writes persistent config to `~/.config/zoomeye/setting/` and cache to `~/.config/zoomeye/cache`, and shows inline `api_key="..."` in the Python SDK snippet (`line 463`). Contradicts `source.json` (`credentials: []`, `filesystem.write: "working-folder"`, `persistent_changes: false`). **Fix:** Have the user authenticate outside chat (or use one declared env var without CLI/chat exposure), remove inline API keys, and explicitly declare config/cache paths or run statelessly.
  - `source.json:46` — **§5**: Declares `executes_code: false` even though the skill instructs running `which zoomeye`, `zoomeye -v`, `zoomeye info`, `zoomeye init`, `zoomeye search`, `pip3 install zoomeye`, and Python SDK calls. **Fix:** Update `executes_code` to include `bash`/`python` (or `zoomeye`/`python`).
- **notes:**
  - **R20 boundary check:** Passive cyberspace asset/exposure discovery is allowed (defensive/research scope, not exploitation), though examples querying admin/login pages, `phpMyAdmin`, webcams, RDP/SSH/Telnet with `is_honeypot!="True"` (`SKILL.md:393,407,410`) warrant an explicit authorized-use-only disclaimer.
  - **R16:** `zoomeye search ... -pagesize 1000 -save` (`SKILL.md:348`) consumes paid API quota/credits and writes files, and `zoomeye clear -setting` (`line 91`) deletes stored credentials — gate both on explicit user confirmation.
  - Frontmatter `name: zoomeye-search` differs from directory/source id `zoomeye-org-search`.
- **summary:** Detailed Chinese-language ZoomEye CLI v3.0.0 search guide, blocked by unpinned `pip3 install`, asking users to send non-expiring API keys in chat / inline CLI args, undeclared `~/.config/zoomeye/` writes, and `executes_code: false` mismatch.
