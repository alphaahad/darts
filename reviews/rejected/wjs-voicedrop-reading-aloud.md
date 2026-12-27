# wjs-voicedrop-reading-aloud

- **Source:** Jianshuo Wang (MIT) — see `reviews/wjs-voicedrop-reading-aloud/2026-12-21-second-review.md`
- **Date:** 2026-12-27 (rejected following 2026-12-21 independent second review)
- **Decision:** Rejected.
- **Rule(s):** R12, R18
- **Reason:** Invokes unreviewed scripts outside the skill folder (`~/code/lab/volcano-tts/tts.py`, `~/.claude/skills/wjs-transcribing-audio/scripts/volc_asr_stream.py`) that handle credentials and upload audio to undeclared API endpoints (`capabilities.network` only lists the docs URL `www.volcengine.com`, and `credentials` is `[]`).
