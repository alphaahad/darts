# Review checklist: `sentence-transformers`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/orchestra-research/ai-research-skills @ `773a52944ba4747a18bd4ae9ade53fff041adcbc` (path `15-rag/sentence-transformers`)
- **Content SHA-256:** `86d6a171fca236f39bd9d1a1db395d2332400e830748ec7c7e4e5cddbc943713`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `references/models.md` | 123 lines | yes |
| `SKILL.md` | 255 lines | yes |

## Findings disposition

One R11 advisory: the installation example `pip install sentence-transformers` is unpinned, so installs_packages is []. The skill itself installs nothing; the user chooses to install the library, and model files are downloaded by the library from Hugging Face. The huggingface.co / sbert.net links are references. Code snippets are examples for the agent to adapt, not bundled code.

## Capabilities

Instructions only - reads the user's code and data in the working folder and writes adapted embedding scripts there; no bundled code, no network domain of its own, no credentials, no installs by the skill, no destructive actions.

## Modifications

None - copied verbatim.
