# Second review: `torchdrug`

- Reviewer: independent AI second review (`research` subagent, Chunk 9, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **SEE BELOW**

### `torchdrug`
- `risk_class_declared`: `C` | `risk_class_recommended`: `C`
- `verdict`: `REQUEST CHANGES`
- `files_read`: `source.json` (96L), `SKILL.md` (267L), `LICENSE.md` (21L), `CHANGES.md` (20L), `references/core_concepts.md` (256L), `references/datasets.md` (248L), `references/knowledge_graphs.md` (232L), `references/models_architectures.md` (225L), `references/molecular_generation.md` (252L), `references/molecular_property_prediction.md` (260L), `references/protein_modeling.md` (252L), `references/retrosynthesis.md` (265L), `references/review.md` (125L)
- `blockers`:
  - `SKILL.md` (`SAFETY.md` R23): `source.json:9` places this skill in `health/life-sciences` (**regulated** market per `TAXONOMY.md`, covering ClinTox toxicity, drug repurposing, and retrosynthesis), yet `SKILL.md` lacks explicit R23 wording stating outputs are not medical/clinical advice and when a qualified professional should be consulted (current notes at `SKILL.md:215-216`, `knowledge_graphs.md:199`, and `retrosynthesis.md:240` cover experimental/chemistry validation only). **Fix:** add a short "Research use only / not medical or clinical advice" section to `SKILL.md` (matching `tamarind`/`tiledbvcf`) and log in `CHANGES.md`.
- `notes`: Stale `network` entries in `source.json:59,63-64` (`arxiv.org`, `doi.org`, `export.arxiv.org`) remain after the citation section was removed — remove them. Dataset/weight examples write under `~/molecule-datasets/`, `~/protein-datasets/`, `~/kg-datasets/`, `~/model-weights/esm/` (outside declared `working-folder`). All installs are exact-pinned and match `source.json:70-82`. `LICENSE.md` vs `SKILL.md:4` library licence note is already documented in `CHANGES.md:20`. Good `torch.load` pickle and ClinTox MD5 checks.
- `summary`: Rigorous TorchDrug 0.2.1 skill with pinned dependencies and strong integrity warnings, blocked solely on adding the required R23 regulated-market disclaimer to `SKILL.md`.
