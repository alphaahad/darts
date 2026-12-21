# Review Checklist - `nw-at-completeness-check`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/nwave-ai/nwave @ `1b94bacdc998051679bfb1b26d44f5298be0b7cf` (path `nWave/skills/nw-at-completeness-check`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2026 Alessandro Di Gioia & Michele Brissoni)
- **Content SHA-256 (upstream, from scan):** `50eb7e93b6f5ce3d767c0d41b671db8e890697b9fa0ba25fd0c66c46e988eb13`
- **Files read:** LICENSE (21 lines), SKILL.md (164 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read="working-folder", write="none"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** none - copied verbatim.
- **Notes:** Knowledge-only review criteria. Frontmatter sets user-invocable: false and disable-model-invocation: true, so it is meant to be loaded by the nWave orchestration (sibling skill nw-test-design-mandates not bundled). Role corrected from media/journalism to engineering/qa.
