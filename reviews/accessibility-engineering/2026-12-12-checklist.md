# Review record: accessibility-engineering

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 3 upstream files and the root LICENSE at `57d90c8` (MIT). The repo is not archived and not a fork. The diff matches CHANGES.md: `npx --yes` → `npx --no`, a consent note, outside links removed, LICENSE added. Notices are present. One one-line comment change is undeclared (change 5).
- **Code:** `audit-a11y.sh` read in full. The target is quoted, and `node -e` only interpolates the mktemp path. The script fails closed when either tool fails.
- **Scanner:** 2 benign hits, an HTML comment inside a code sample and `rm -rf` on the script's own mktemp folder.
- **Tool dependencies, checked at the pinned versions:** `@axe-core/cli@4.13.0` depends on `chromedriver: "latest"` and reads `~/.browser-driver-manager/.env` on every run. chromedriver's installer contacts `googlechromelabs.github.io`.
- **WCAG facts are correct:** contrast thresholds, SC 2.5.8 (24px) vs SC 2.5.5 (44px), and the VoiceOver keys.

Blockers: none

Proposed changes:
1. **Missing download host.** Add `googlechromelabs.github.io` to `source.json` `capabilities.network`, and to `SKILL.md` line 34 after "storage.googleapis.com". Reason: chromedriver's postinstall contacts it, and the declaration must be exact (section 5).
2. **Unpinned driver.** In the `SKILL.md` line 34 prerequisite note, add: "Install them as exact dev dependencies with a lockfile (`npm install --save-dev --save-exact @axe-core/cli@4.13.0 pa11y@9.1.1`) and tell the user that @axe-core/cli pulls the latest chromedriver, which is not pinned." Reason: R11/T11.
3. **Paths outside the working folder.** In `source.json`, change the filesystem entries:
   - read: `["working-folder", "~/.browser-driver-manager/.env"]`
   - write: `["working-folder", "system temp (deleted on exit)", "~/.npm and ~/.cache/puppeteer (only on the user-approved install)"]`

   Reason: all three paths are touched and none is declared.
4. **Legal claim.** `SKILL.md` line 99: "Internal tools are subject to the same regulations." → "Internal tools are often covered by the same laws and policies (employment and public-sector rules vary by country)." Reason: a region-specific legal claim stated as universal.
5. **Undeclared diff.** `CHANGES.md` row 3: add "and the code comment 'Keep the JSON for the accessibility-auditor' became 'Keep the JSON report'". Reason: this diff is not declared.

Decide:
- Accept the partial sandbox result, or rerun with node and the two pinned tools installed so a real audit and the tools' network use can be observed? Not verified:
  - a real audit and report parsing;
  - the tools' install-time and run-time network and filesystem behaviour;
  - whether the agent asks before downloading.
- Keep Class C (recommended, the cautious choice): the skill contacts nothing itself, but the install the user approves does.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class C: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/accessibility-engineering/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
