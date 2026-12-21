# Review checklist: `connecting-streamlit-to-snowflake`

- **Skill:** Connecting Streamlit to Snowflake (`connecting-streamlit-to-snowflake`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/iusztinpaul/designing-real-world-ai-agents-workshop @ `ea4f6e949f66a3535e54ed02f345e2ec64b2176e` (path `.agents/skills/developing-with-streamlit/skills/connecting-streamlit-to-snowflake`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 Paul Iusztin, Towards AI Inc`
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1085 B) SKILL.md (5042 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/connecting-streamlit-to-snowflake/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: docs.streamlit.io.
- **Category (final):** primary `engineering/data-eng`, also: data/bi.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["snowflakecomputing.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: guidance for apps that connect to Snowflake (declared snowflakecomputing.com). Credentials live in the user's .streamlit/secrets.toml, which the skill says never to commit and to gitignore. The frontmatter says Apache-2.0 but the folder LICENSE is MIT - recorded MIT.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
