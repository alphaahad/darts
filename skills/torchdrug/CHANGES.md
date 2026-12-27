# Changes from the original

**Skill:** `torchdrug`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/torchdrug @ `157fc7be3a4b6784821be0b58fa19d69b26990e0`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-18 | `SKILL.md`, `references/review.md` | Pinned the build tools in the install commands: `setuptools==80.10.2` (was `setuptools<81`) and `wheel==0.45.1` (was unpinned `wheel`) | SAFETY.md R11 (unpinned installs) | not yet |
| 2026-12-18 | `SKILL.md` | Removed the "Citing Scientific Agent Skills" section | SAFETY.md R24 and R12 (unrequested citation insertion and arXiv fetch) | not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Added R23 research-only disclaimer; removed stale `arxiv.org`/`doi.org`/`export.arxiv.org` from `source.json:network` | SAFETY.md R23, §5 | not yet |

Each changed file starts with a notice like:

```
Modified by Darts, 2026-12-18: <short description>. Original: <url>
```

Note: the `SKILL.md` frontmatter says `license: Apache-2.0 license` (the upstream TorchDrug library's licence), while the skill's own `LICENSE.md` is MIT from K-Dense Inc. The skill's own files are hosted under the MIT licence in `LICENSE.md`; nothing was changed for this.
