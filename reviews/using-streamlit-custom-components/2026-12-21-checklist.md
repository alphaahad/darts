# Review checklist: `using-streamlit-custom-components`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/iusztinpaul/designing-real-world-ai-agents-workshop @ `ea4f6e949f66a3535e54ed02f345e2ec64b2176e` (path `.agents/skills/developing-with-streamlit/skills/using-streamlit-custom-components`)
- **Content SHA-256:** `54d2f3ea2a74aabf2cd3c99bc7390f37794366631351dbb41f189bbf5a3b845a`
- **Risk class:** A
- **Verdict:** **Dropped** - copied third-party skill; conflicting licence

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 170 lines | yes |

## Findings disposition

The skill's frontmatter says Apache-2.0, while the repository LICENSE is MIT (Paul Iusztin, Towards AI). The path shows it is a vendored copy of Streamlit's own `developing-with-streamlit` skill (upstream: streamlit/agent-skills, Apache-2.0) inside a workshop repository. AGENTS.md: never take a skill from a repository that copies other people's skills; CREDITS.md section 2: conflicting licences are link-only. Content was read in full: a harmless guide to third-party Streamlit components (`uv add` installs chosen by the user). If wanted, take it from streamlit/agent-skills directly. No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
