# Second review: `remotion`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `remotion`
- **risk_class_declared:** B | **risk_class_recommended:** C (if ElevenLabs workflow stays) or B (if made local/user-run only)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (73), `LICENSE` (201), `CHANGES.md` (3), `SKILL.md` (96). (No bundled code files.)
- **blockers:**
  - `source.json:47-58`, `SKILL.md:67,72,93` — **§4/§5 risk class & capability mismatch**: declared `risk_class: "B"`, `network: []`, `credentials: []`, yet `/video-toolkit` instructs generating ElevenLabs voiceover using the ElevenLabs Python SDK, which contacts `api.elevenlabs.io` and requires an API key (`ELEVENLABS_API_KEY`). **Fix:** Either reclassify to `C` and declare `network: ["api.elevenlabs.io"]` + `credentials: ["ELEVENLABS_API_KEY"]` (with user confirmation before paid TTS spend), or clarify `/video-toolkit` writes local code/assets only and the user generates audio externally.
- **notes:**
  - **CREDITS.md** consistency: `source.json:31-38` credits `Eigent AI` under `Apache-2.0` (`LICENSE:189`), while `SKILL.md:4,6,17` lists `author: remotion-dev (github.com/remotion-dev/remotion)` (Remotion itself has a separate commercial/source-available licence for the library; clarify this is Eigent AI's Apache-2.0 skill doc referencing Remotion).
  - Unpinned package installs were already removed and `npx --no-install remotion render` is used (`CHANGES.md` and `SKILL.md:9` notice present).
- **summary:** Darts properly removed unpinned installs from `SKILL.md`, but `/video-toolkit` still calls for ElevenLabs API voiceover generation without Class C / network / credential declarations, and the `author:` frontmatter should be reconciled with `source.json`.
