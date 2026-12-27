# Second review: `prompt-guard`

- Reviewer: independent AI second review (`research` subagent, Reclassified Set 2)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist, audit, or sandbox report; did not write or contribute to this skill.

### `prompt-guard`
- **risk_class_declared:** `B`
- **risk_class_recommended:** `C` (if the agent runs the `pip install` and HuggingFace model download) or `A` (if strictly reference code examples for the user's own app per §4)
- **verdict:** `REQUEST CHANGES`
- **files_read:**
  - `skills/prompt-guard/CHANGES.md` (11 lines)
  - `skills/prompt-guard/LICENSE` (21 lines)
  - `skills/prompt-guard/SKILL.md` (314 lines)
  - `skills/prompt-guard/source.json` (70 lines)
- **blockers:**
  - `skills/prompt-guard/source.json:47-59` — **§5 (Capability declaration mismatch)**: `CHANGES.md:11` states the skill "executes Python and downloads model weights" and `SKILL.md:21` includes `pip install transformers==4.46.3 torch==2.5.1` plus `AutoModelForSequenceClassification.from_pretrained("meta-llama/Prompt-Guard-86M")` (`SKILL.md:30-32`), yet `source.json` declares `risk_class: "B"`, `executes_code: false`, `network: []`, and `installs_packages: []`. **Exact fix:** If the agent is expected to execute the Python code and download model weights, update `source.json` to `risk_class: "C"`, `executes_code: ["python"]`, `installs_packages: ["transformers==4.46.3", "torch==2.5.1"]`, and `network: ["huggingface.co"]` (with domain justification). Alternatively, if the snippets are strictly examples for the user's own application (§4), align `risk_class` (`"A"`) and `CHANGES.md`.
- **notes:**
  - No R1–R24 safety violations in `SKILL.md`; the content is a defensive guide for Meta's Prompt Guard 86M classifier.
  - `SKILL.md:8` frontmatter still lists unpinned `dependencies: [transformers, torch]`, though `SKILL.md:21` pins `transformers==4.46.3 torch==2.5.1`.
- **summary:** Defensive guide for Meta's Prompt Guard 86M prompt-injection detector with no malicious instructions, but `source.json` capability declarations (`executes_code`, `installs_packages`, `network`) contradict `CHANGES.md` and `SKILL.md` (§5).

---
