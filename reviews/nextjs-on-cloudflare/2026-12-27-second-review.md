# Second review: `nextjs-on-cloudflare`

- Reviewer: independent AI second review (`research` subagent, Chunk 5, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REJECT**

### `nextjs-on-cloudflare`
- **risk_class_declared / recommended:** `C` / `C`
- **verdict:** `REJECT`
- **files_read:** `CHANGES.md` (11), `LICENSE` (202), `SKILL.md` (37), `source.json` (79), `references/skill-feedback.md` (43)
- **blockers:**
  - `SKILL.md:3,21-25` — **R11 & R14**: Instructs running unpinned `npx skills add cloudflare/vinext`, executing an unpinned npm package and installing unreviewed upstream skills from `main` into the agent's skill directory.
  - `SKILL.md:27,30,33` — **R4 & SAFETY.md §2.4**: Instructs the agent to fetch and follow unpinned upstream `main`-branch `SKILL.md` files directly from GitHub ("Then read and follow the applicable upstream `SKILL.md`").
  - `source.json:50,55-59` — **§5 capability mismatches**: `executes_code: false` (runs `npx`), `installs_packages: []`, and `network: ["api.cloudflare.com"]` omits `github.com`, `registry.npmjs.org`, and `developers.cloudflare.com`.
  - `source.json:37` & `CHANGES.md:4` — **CREDITS.md**: Corrupt `copyright` field (`"\"Licensor\" shall mean the copyright owner or entity authorized by"`) and broken URL (`https://cloudflare/skills`, missing `github.com/`).
- **summary:** Thin wrapper whose core mechanism is installing and following unpinned remote `main`-branch skills via `npx skills add`, violating R4, R11, and R14 fundamentally. Reject unless replaced with pinned, reviewed local copies.
