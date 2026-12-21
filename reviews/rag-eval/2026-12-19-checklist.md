# Review checklist: `rag-eval`

- **Skill:** RAG Eval (`rag-eval`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/glebis/claude-skills @ `6445d5845e6e15394cf9e37a9568555b0ebe9f74` (path `rag-eval`, retrieved 2026-12-19)
- **Content SHA-256:** `11b4a82008ed8a7ea0f8ce58a38864bc6b6227e2680a8f47bec7957e9a5d55aa` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2025-2026 Gleb Kalinin
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1074 bytes | yes |
| `SKILL.md` | 6150 bytes | yes |
| `scripts/session_ingest.py` | 5915 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: none
- Domains found: none

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | Pass | The bundled script was read in full; it only parses local transcripts the user names and prints JSON. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class B - nothing was run in this prep. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["python"], "filesystem": {"read": ["working-folder", "~/.claude/projects/<session>.jsonl", "~/.skill-studio/sessions/<session>/transcript.md"], "write": "working-folder"}, "network": [], "credentials": ["OPENROUTER_API_KEY", "OPENAI_API_KEY"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`engineering/ml-ai` (also: `data/scientist`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes

The bundled `scripts/session_ingest.py` is deterministic regex extraction: it reads a session transcript only when the user names one, and writes nothing (JSON to stdout). The two provider keys are alternatives (one of them), read from the environment and never written. The skill also names several files it expects (`eval_sweep.py`, `references/`, `assets/`) that are not present in the upstream folder; that is a completeness issue, not a safety one, so it is recorded rather than fixed.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
