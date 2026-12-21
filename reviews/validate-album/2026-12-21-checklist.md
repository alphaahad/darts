# Review Checklist - `validate-album`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills @ `f43666fb5885981e3a6bda3f40c59d3295124cea` (path `skills/validate-album`)
- **Licence:** CC0-1.0 (`LICENSE`; no copyright line)
- **Content SHA-256 (upstream, from scan):** `1a9bc5445288482bb9b61d0c93e308be45f4637238bd1a5f0902934227d7d2b6`
- **Files read:** LICENSE (116 lines), SKILL.md (235 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read=["~/.bitwize-music/config.yaml", "the configured content_root and audio_root folders"], write="none"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** none - copied verbatim.
- **Notes:** CC0-1.0. Read-only checks (`test -d`, `ls`, reading track files) and the bitwize-music MCP tools (not bundled). It prints `mv` fix commands for the user but does not run them. Role corrected from media/journalism to design/music-audio.
