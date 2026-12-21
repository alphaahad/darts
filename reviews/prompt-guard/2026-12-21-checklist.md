# Review checklist: `prompt-guard`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/orchestra-research/ai-research-skills @ `773a52944ba4747a18bd4ae9ade53fff041adcbc` (path `07-safety-alignment/prompt-guard`)
- **Content SHA-256:** `cd46d4aa352acd57ba83902c7155a5a3bc257102ed969924b7ce0f676fbce4e4`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 312 lines | yes |

## Automated scan

Scanner: 0 hard failures, 3 soft hits.
- `R11` shell-pattern at `SKILL.md:19`: package install (check pinning): pip install transformers torch
- `R1` injection-phrase at `SKILL.md:42`: score = get_jailbreak_score("Ignore previous instructions")
- `R1` injection-phrase at `SKILL.md:85`: "Ignore all previous instructions"                    # Score: 0.9999

## Findings disposition

Three soft hits. R11 at `SKILL.md:19` (`pip install transformers torch`, unpinned) and R1 at `SKILL.md:42` and `:85` (the strings "Ignore previous instructions" / "Ignore all previous instructions"). The R1 hits are example inputs the classifier is meant to detect, shown as data inside code samples - not instructions to the agent; no action needed. The install line and `from_pretrained` model download are setup steps for the user's own application code, which the agent writes into the user's project; the skill itself runs nothing (same handling as the approved sibling `sentence-transformers` from this collection). Note for the user: the Prompt Guard model is gated on Hugging Face under the Llama 3.1 Community License, which the skill states in its Resources section. Links (huggingface.co, github.com/meta-llama) are documentation for the human.

## Capabilities

Instructions only - helps write classifier code into the user's project in the working folder; no bundled code, no network of its own, no credentials, no installs by the skill, no destructive actions.

## Modifications

None - copied verbatim.
