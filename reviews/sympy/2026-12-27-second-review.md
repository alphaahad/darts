# Second review: `sympy`

- Reviewer: independent AI second review (`research` subagent, Chunk 9, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **SEE BELOW**

### `sympy`
- `risk_class_declared`: `B` | `risk_class_recommended`: `B` (currently `C` until citation/fetch section is removed)
- `verdict`: `REQUEST CHANGES`
- `files_read`: `source.json` (79L), `SKILL.md` (410L), `LICENSE.md` (21L), `CHANGES.md` (11L), `references/advanced-topics.md` (651L), `references/code-generation-printing.md` (632L), `references/core-capabilities.md` (376L), `references/core_capabilities.md` (195L), `references/matrices-linear-algebra.md` (531L), `references/physics-mechanics.md` (630L), `references/review.md` (88L)
- `blockers`:
  - `SKILL.md:395-410` (`SAFETY.md` R24, R12, §8 E): still contains `## Citing Scientific Agent Skills`, instructing the agent to insert an unrequested citation into the user's manuscript/report/presentation/code release (`R24`) and fetch `https://arxiv.org/abs/2609.00065` or plaintext **`http://export.arxiv.org/api/query?id_list=2609.00065`** (`R12` undeclared network fetch, HTTP, contradicts `risk_class: "B"` / `network: []`). **Fix:** remove lines 395–410 entirely (matching `statsmodels`/`torchdrug`/`transformers`) and log in `CHANGES.md`.
- `notes`: `SKILL.md:4` frontmatter lists SymPy's library licence URL while `LICENSE.md` is MIT for the skill files (note in `CHANGES.md`). Install commands are properly pinned (`sympy==1.14.0`, `numpy==2.5.3`, `scipy==1.18.1`, `matplotlib==3.11.2`). Strong `parse_expr`/`sympify`/`lambdify`/`pickle` warnings are included.
- `summary`: Solid local symbolic math skill with pinned dependencies and good code-execution warnings, blocked because the unrequested citation + HTTP arXiv fetch section was missed during cleanup.
