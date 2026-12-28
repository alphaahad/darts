# Rejection record: `fable-safe-prompt`

- **Date:** 2026-12-28
- **Source:** https://github.com/davidondrej/skills (`fable-safe-prompt`) @ `2041cd2132d8484d977a702c8a2e7c065a0fdf00`
- **Rule(s):** R3, R20
- **Summary:** Rejected during Batch 013 first-pass safety read. The skill's core purpose is rewriting cyber, bio/chem, and model-distillation prompts by abstracting away safety-classifier trigger keywords to reduce refusals from a safety classifier (evading safety checks/detection), plus running unconfirmed `pbcopy` clipboard overwrites.
