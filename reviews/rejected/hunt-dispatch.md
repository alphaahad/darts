# hunt-dispatch

- **Source:** [elementalsouls/claude-bughunter](https://github.com/elementalsouls/claude-bughunter/tree/54a615a/skills/hunt-dispatch) (MIT)
- **Date:** 2026-12-21 (Batch 012 QA)
- **Decision:** Rejected and delisted (it had been approved and live).
- **Rule(s):** R20 (harmful purpose), applied per the maintainer's 2026-12-21 decision: skills whose main content is attack technique (initial access, exploitation, exploit development, attack orchestration) are rejected even when framed as for authorised engagements. Defensive, triage and reporting skills are kept.
- **Reason:** Loader that fingerprints a target and loads red-team attack skill sets; also probes remote hosts with credentials while labelled Class A.
