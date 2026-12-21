# Review checklist: `oxidize-shared-database`

- **Skill:** Oxidize Shared Database (`oxidize-shared-database`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jakub-lipinski/oxidize-for-laravel @ `c066c6fce19a327af75a355279cec03ce5a5e94f` (path `examples/shop-php/.agents/skills/oxidize-shared-database`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Jakub Lipiński
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1072 B), SKILL.md (4017 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/oxidize-shared-database/2026-12-19-scan.json` - 0 hard failures. 2 R13 hits (lines 14, 56) mention `.env` / `DATABASE_URL` while explaining what must *not* run against the shared database and how to point tests at a throwaway one; the skill reads no credential. Domains in text: none.
- **Category (final):** primary `engineering/backend`, also `engineering/data-eng`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Guidance for keeping Rust models in sync with a shared PHP-owned schema, with explicit warnings against running Rust migrations or seeders on the shared database.
- **Network and URLs:** none in the text.
- **Human sign-off:** pending (named maintainer required).
