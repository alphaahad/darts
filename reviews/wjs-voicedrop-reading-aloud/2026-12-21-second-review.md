# Second review: `wjs-voicedrop-reading-aloud`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 105 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 74 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/wjs-voicedrop-reading-aloud/2026-12-19-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/wjs-voicedrop-reading-aloud` (0 hard failures; 4 R13 `.env` wording hits, all negations such as "do not read or print ~/code/.env", i.e. false positives).

- Risk class: C (agree — following the skill runs a TTS script and sends text to the Volcengine API with the user's credentials; MCP `read_article`, WebFetch and a cross-skill ASR script are also involved)
- Verdict: REQUEST CHANGES
- Blockers:
  1. **Capability declaration incomplete (SAFETY.md §5, R12/R18, checklist E).** The skill's stated purpose sends the user's text to the Volcengine/Doubao seed-tts-2.0 API via the local `tts.py`. `capabilities.network` lists only `www.volcengine.com`, which is the voice-docs link on line 97 — the actual TTS API endpoint is neither declared nor justified.
  2. **Credentials undeclared (§5 F).** The skill requires the user to have Volcengine TTS credentials set in the environment for `tts.py`, but `capabilities.credentials` is `[]` and no environment variable is named. One declared env var for the declared service would satisfy Class C.
  3. **Executes unreviewed code outside the skill folder (§5, checklist C/E; T5/T11).** Lines 11 and 76 invoke `~/code/lab/volcano-tts/tts.py` and line 81 invokes `~/.claude/skills/wjs-transcribing-audio/scripts/volc_asr_stream.py`. Neither script is bundled or reviewed here; the first holds the credentials and the second uploads audio to an ASR service whose domain is not declared. A hosted skill should not hand the user's key to an arbitrary local script the registry never saw.
- Notes:
  - Provenance: MIT licence copied verbatim, matches `source.json` (Copyright (c) 2026 Jianshuo Wang (王建硕)); pinned commit recorded; author credited; modification notice at top of `SKILL.md` and a `CHANGES.md` row describe the removal of `source ~/code/.env`. That removal is correct and the remaining `.env` mentions are prohibitions.
  - No prompt injection, no reviewer-addressed text (R5), no hidden/encoded content; Chinese text is ordinary instructions.
  - Rule 3 (line 17) allows skipping the "show the script to the user" step in headless/automation. It is non-destructive (audio output only) but is a confirmation-skip; consider keeping the confirmation unconditional.
  - `SendUserFile`, `WebFetch`/browse and the VoiceDrop MCP `read_article` are agent tools; the MCP server is user-installed and reads on the user's account — list it in the justification.
  - Cosmetic: `afinfo` (line 81) is macOS-only.
