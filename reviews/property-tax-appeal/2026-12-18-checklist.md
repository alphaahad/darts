# Review checklist: `property-tax-appeal`

- **Reviewer:** AI-assisted first pass (SubQ Savant 1.4 via OpenCode); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`
- **Content SHA-256:** `bc397f23727e0acb9ceaba6d325c7c4746a81713b21fe3896047cd92b95f25cb`
- **Risk class:** A (instructions only)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill. ☑

## Verdict

**Prepared** - awaiting sign-off by the named human maintainer.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 70 | ☑ |
| `LICENSE` (MIT, repository root) | 21 | ☑ |

## Automated scan ([SAFETY.md §9](../../SAFETY.md#9-automated-scanning))

| Check | Result | Note on each hit |
|---|---|---|
| File inventory | Pass | Two text files; no binaries, archives, symlinks or type mismatches |
| Hidden Unicode | Pass | None |
| Encoded / high-entropy content | Pass | None |
| Injection patterns | Pass | No scanner findings. |
| Hidden markup | Pass | None |
| Secrets | Pass | None |
| Static analysis | N/A | No code files |
| Dependency vulnerabilities | N/A | No dependencies |
| URLs and domains | Pass | `mohitagw15856.github.io` - documentation/playground link in the closing line; not contacted by the skill |
| Shell patterns | Pass | None |

## Findings disposition

No scanner findings to disposition.

## Safety checklist ([SAFETY.md §8](../../SAFETY.md#8-review-checklist))

- **A. Provenance and licence:** Pass - source URL, pinned commit and retrieval date recorded; author Mohit Aggarwal (mohitagw15856) credited; MIT allows redistribution; upstream is the author's own collection, not an impersonating fork.
- **B. Instructions:** Pass - description matches the skill; no override/hide/skip-safety instruction (R1-R3); no fetch-and-obey (R4); no reviewer-directed text (R5); no hidden content (R6, R7); no commands beyond ordinary Markdown drafting.
- **C. Code:** N/A - no scripts; instructions only.
- **D. Dependencies:** N/A - none.
- **E. Network (Class C):** N/A - Class A, no network use.
- **F. Credentials and personal data:** Pass - no credential or key access; no personal data collection beyond what the task supplies.
- **G. System integrity:** Pass - no persistent changes, no privilege elevation, no agent-configuration changes.
- **H. Behaviour (Class B, C):** N/A - Class A.
- **Regulated field (R23):** Regulated field (finance/tax): the skill states it is not tax or legal advice and tells the user to confirm with the local assessor's office and consider a professional for high-value properties. R23 met.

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
