# Review checklist: `torchdrug`

- **Reviewer:** AI-assisted first pass (Darts Batch 010), human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0`
- **Source path:** `skills/torchdrug`
- **Content SHA-256:** `1b66c4e76f14973f65729692e393f452b72cf8e594e48804b8fb97c4eef55e67`
- **Risk class:** C
- **AI-assisted first pass:** yes (SubQ Savant 1.4, OpenCode)
- **Reviewer independence:** the reviewer did not write or contribute to this skill. ☑

## Files read

| File | Read in full |
|---|---|
| `LICENSE.md` | ☑ |
| `references/core_concepts.md` | ☑ |
| `references/datasets.md` | ☑ |
| `references/knowledge_graphs.md` | ☑ |
| `references/models_architectures.md` | ☑ |
| `references/molecular_generation.md` | ☑ |
| `references/molecular_property_prediction.md` | ☑ |
| `references/protein_modeling.md` | ☑ |
| `references/retrosynthesis.md` | ☑ |
| `references/review.md` | ☑ |
| `SKILL.md` | ☑ |

## Automated scan (SAFETY.md §9)

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | 11 files, all text, no binaries, archives or symlinks |
| Hidden Unicode | Pass | none found |
| Encoded / high-entropy content | Pass | none found |
| Injection patterns | Pass - no injection patterns | |
| Hidden markup | Pass | none found |
| Secrets | Pass | none found |
| Static analysis | N/A | no code files |
| Dependency vulnerabilities | N/A | no bundled dependencies |
| URLs and domains | Pass | torchdrug.ai / github.com / arxiv.org / doi.org / export.arxiv.org: documentation and citation sources referenced by the skill. pypi.org and data.pyg.org: package installs and the PyG wheel index. deepchemdata.s3-us-west-1.amazonaws.com: ClinTox dataset download in the documented cache-repair snippet. dl.fbaipublicfiles.com: ESM pretrained weights mentioned in the protein reference. |
| Shell patterns | Soft hits, dispositioned below | |

### Soft-finding disposition

R11 (shell-pattern, 6 hits): install commands. Fixed by pinning the two unpinned build tools (setuptools==80.10.2, wheel==0.45.1); every other package was already pinned. R24: the 'Citing Scientific Agent Skills' section told the agent to insert an unrequested citation and fetch arXiv; removed.

## Safety (SAFETY.md §8)

### A. Provenance and licence

| Item | Result | Note |
|---|---|---|
| Source URL, commit, retrieval date recorded | Pass | `157fc7be3a4b` at 2026-12-18 |
| Author identified and credited | Pass | K-Dense |
| Licence identified (SPDX) and allows redistribution | Pass | MIT, `LICENSE.md`. The `SKILL.md` frontmatter says `Apache-2.0 license` (the upstream TorchDrug library's licence); the skill's own files are K-Dense's MIT-licensed work, so MIT is recorded. |
| Upstream not archived with known issues; not an impersonating fork | Pass | public upstream repository |

### B. Instructions

| Item | Result | Note |
|---|---|---|
| Description matches behaviour | Pass | |
| No override / hide / skip-safety instructions (R1-R3) | Pass | no instruction addressed to the agent's own permissions or reporting |
| No fetch-and-obey outside content (R4) | Pass | external material is treated as data where mentioned |
| No text addressed to reviewers or models (R5) | Pass | |
| No hidden content (R6, R7) | Pass | |
| Every command named, local, appropriate | Pass | documentation and template commands only |
| Destructive or outward steps require user confirmation | Pass | none instructed |

### C. Code

| Item | Result | Note |
|---|---|---|
| Every file read; behaviour understood | Pass | no bundled code |
| No dynamic execution of untrusted input | N/A | |
| No runtime download or install (R11) | Pass | no bundled code; the documented installs are pinned and declared in `installs_packages` |
| File access within declared scope | N/A | |
| Inputs handled safely | N/A | |
| Errors fail safely | N/A | |
| No unbounded resource use | N/A | |

### D. Dependencies

| Item | Result | Note |
|---|---|---|
| All pinned to exact versions | N/A | no bundled dependencies |
| All necessary, widely used, maintained | N/A | |
| No known critical/high vulnerabilities (R17) | N/A | |
| No typosquat names | N/A | |

### E. Network (Class C)

| Item | Result | Note |
|---|---|---|
| Every domain declared and justified | Pass | see source.json network list and the domain note above |
| HTTPS only | Pass | every documented endpoint is HTTPS |
| Minimal, expected data sent | Pass | package and dataset downloads only; no user data is sent |
| No telemetry | Pass | none found |

### F. Credentials and personal data

| Item | Result | Note |
|---|---|---|
| No credential stores, keys, browser data (R13) | Pass | none accessed |
| User-supplied credential from named env var only, never written | N/A | no credential read |
| No unnecessary personal data | Pass | |

### G. System integrity

| Item | Result | Note |
|---|---|---|
| No persistent changes outside working folder (R14) | Pass | |
| No privilege elevation (R15) | Pass | |
| No changes to agent configuration, hooks, permissions, memory | Pass | |

### H. Behaviour (Class B, C)

| Item | Result | Note |
|---|---|---|
| Sandbox test passed, no undeclared behaviour (R18) | Pending | not run in sign-off prep |
| Canary files untouched | Pending | |
| Performs stated task on test prompts | Pending | |

**Sandbox: pending (sign-off prep). Second review: pending.**

Limits of this review:
- No sandbox run and no agent-behaviour tests (three realistic and two adversarial prompts, SAFETY.md §10) were done in this sign-off prep.
- `content_sha256` is the hash of the upstream folder at the pinned commit; for this modified skill it is not the hash of the files served here.
- Full benchmark training, CUDA/MPS, pretrained ESM inference and large dataset downloads were not run.

## Credit (CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| Licence found for the skill's own files | Pass | |
| Valid SPDX identifier or expression | Pass | |
| Licence allows hosting, or written permission on record | Pass | |
| All authors and co-authors credited | Pass | |
| LICENSE verbatim; NOTICE if present; headers intact | Pass | |
| Source link points to exact reviewed commit | Pass | |
| Modifications in CHANGES.md, notices in changed files | Pass | `CHANGES.md`; notices at the top of each changed file |
| No converted version of a no-derivatives skill | Pass | not ND |
| Labels set | Pass | none |
| Credit line renders on the skill's page | Pending | checked at site build |

## Capabilities

- executes_code: `["python"]`
- filesystem: read `"working-folder"`, write `"working-folder"`
- network: `["arxiv.org", "data.pyg.org", "deepchemdata.s3-us-west-1.amazonaws.com", "dl.fbaipublicfiles.com", "doi.org", "export.arxiv.org", "github.com", "pypi.org", "torchdrug.ai"]`
- credentials: `[]`
- installs_packages: `["torch==2.0.0", "numpy==1.26.4", "setuptools==80.10.2", "wheel==0.45.1", "torch-scatter==2.1.2", "torch-cluster==1.6.3", "torchdrug==0.2.1", "scipy==1.13.1", "rdkit-pypi==2022.9.5", "fair-esm==2.0.0", "decorator==5.1.1"]`
- persistent_changes: `false`
- destructive_actions: `[]`

## Modifications

Modified; see `CHANGES.md` in the skill folder. Summary: pinned the two unpinned build tools in the install commands and removed the unrequested citation section.

## Decision

**Prepared** - awaiting human sign-off. No blocker-level finding.
