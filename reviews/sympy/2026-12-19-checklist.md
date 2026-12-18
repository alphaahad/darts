# Review checklist: `sympy`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/sympy`)
- **Content SHA-256:** `51c9f223ec2f68c8a9d46ebf8f1372cb7f4a1babd330fed1b337c57fde9d15af` (of the prepared folder; the scan copy in this folder holds the intake hash when they differ)
- **Risk class:** B
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read: CHANGES.md, LICENSE.md, references/advanced-topics.md, references/code-generation-printing.md, references/core_capabilities.md, references/core-capabilities.md, references/matrices-linear-algebra.md, references/physics-mechanics.md, references/review.md, SKILL.md

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: R11 at SKILL.md:30 (`uv pip install "sympy==1.14.0"`) - pinned, accepted. R11 at SKILL.md:33 (optional `numpy scipy matplotlib`) - fixed by pinning to the exact tested versions (`numpy==2.5.3`, `scipy==1.18.1`, `matplotlib==3.11.2`).

## Capabilities

Executes Python (the agent runs SymPy examples); reads and writes the working folder; installs only the pinned packages above; no network, credentials, persistence or destructive actions.

## Modifications

SKILL.md: optional install pinned to exact tested versions. CHANGES.md added. No other changes.

## Notes

All 9 files read in full. The skill is markdown instructions with Python examples; no bundled code. It warns explicitly that `parse_expr`, string `sympify` and `lambdify` can execute code and that untrusted input needs an allowlisted grammar - good security guidance. The frontmatter `license:` field points at SymPy upstream (BSD-3-Clause) for the library; the skill folder LICENSE.md is MIT (K-Dense) and governs the skill files, so MIT is recorded. Domains in the scan (docs.sympy.org, github.com, arxiv.org, export.arxiv.org, doi.org) are documentation/citation references, not runtime contacts; the only fetch instruction is conditional citation guidance.

Sandbox: pending (sign-off prep). Second review: pending.
