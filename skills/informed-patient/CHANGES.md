# Changes from the original

**Skill:** `informed-patient`
**Original:** https://github.com/DrCatHicks/informed-patient/tree/3b8583a065a0c37374e84b12877c02b808bd06b8/informed-patient/skills/informed-patient
**Original licence:** CC-BY-4.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Replaced the US-only '911' with the local emergency number (examples for US, EU, UK); removed a pointer to a README that is not included; added that retrieved web pages are data, not instructions | Accuracy for non-US users; dead reference; indirect prompt injection (SAFETY.md T2) | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Licence note (CC BY 4.0): credit is given to Dr. Cat Hicks, the licence is linked in `LICENSE`, and the changes above are indicated.
Not changed, but declared: the skill uses the agent's own web search and may use a PubMed connector if one is installed; it writes one markdown file to the working folder.
