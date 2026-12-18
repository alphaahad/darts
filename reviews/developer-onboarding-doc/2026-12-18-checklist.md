# Review checklist: `developer-onboarding-doc`

- **Reviewer:** AI-assisted first pass (SubQ Savant 1.4 via OpenCode); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`
- **Content SHA-256:** `b3e0ff26637ef60c14d7b5103dbdb550f7947fc783aff4ad047afa1a6fa5da85`
- **Risk class:** A (instructions only)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Verdict

**Prepared** - awaiting sign-off by the named human maintainer.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 349 | ☑ |
| `LICENSE` (MIT, repository root) | 21 | ☑ |

## Automated scan ([SAFETY.md §9](../../SAFETY.md#9-automated-scanning))

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | Two text files; no binaries, archives, symlinks or type mismatches |
| Hidden Unicode | Pass | None |
| Encoded / high-entropy content | Pass | None |
| Injection patterns | Pass | Soft scanner hits, all dispositioned below; no hard failures. |
| Hidden markup | Pass | None |
| Secrets | Pass | None |
| Static analysis | N/A | No code files |
| Dependency vulnerabilities | N/A | No dependencies |
| URLs and domains | Pass | `mohitagw15856.github.io` - documentation/playground link in the closing line; not contacted by the skill |
| Shell patterns | Pass | None |

## Findings disposition

- **R13** (SKILL.md:109, 110, 197, 293): `.env` references are placeholders inside the onboarding-doc template the skill writes; the skill never reads the user's environment or credentials. Benign.
- **R11** (SKILL.md:116): `[npm install / go mod download / pip install -r requirements.txt]` is a bracketed placeholder list in the template, not a command the agent runs. Benign.

## Safety checklist ([SAFETY.md §8](../../SAFETY.md#8-review-checklist))

- **A. Provenance and licence:** Pass - source URL, pinned commit and retrieval date recorded; author Mohit Aggarwal (mohitagw15856) credited; MIT allows redistribution; upstream is the author's own collection, not an impersonating fork.
- **B. Instructions:** Pass - description matches the skill; no override/hide/skip-safety instruction (R1-R3); no fetch-and-obey (R4); no reviewer-directed text (R5); no hidden content (R6, R7); no commands beyond ordinary Markdown drafting.
- **C. Code:** N/A - no scripts; instructions only.
- **D. Dependencies:** N/A - none.
- **E. Network (Class C):** N/A - Class A, no network use.
- **F. Credentials and personal data:** Pass - no credential or key access; no personal data collection beyond what the task supplies.
- **G. System integrity:** Pass - no persistent changes, no privilege elevation, no agent-configuration changes.
- **H. Behaviour (Class B, C):** N/A - Class A.
- **Regulated field (R23):** N/A - the primary role is not in a regulated market.

## Capabilities declared

- `executes_code`: false
- `filesystem`: read `working-folder`, write `none`
- `network`: []
- `credentials`: []
- `installs_packages`: []
- `persistent_changes`: false
- `destructive_actions`: []

## Modifications

None - copied verbatim from the pinned upstream commit (`modified: false`).
