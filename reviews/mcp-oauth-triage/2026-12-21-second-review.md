# Second review: `mcp-oauth-triage`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `skills/mcp-oauth-triage/LICENSE` | 21 | yes |
| `skills/mcp-oauth-triage/README.md` | 99 | yes |
| `skills/mcp-oauth-triage/SKILL.md` | 302 | yes |
| `skills/mcp-oauth-triage/source.json` | 76 | yes (metadata only, per instructions) |
| `skills/mcp-oauth-triage/assets/fixtures/binding_record.json` | 8 | yes |
| `skills/mcp-oauth-triage/assets/fixtures/clean_events.jsonl` | 3 | yes |
| `skills/mcp-oauth-triage/assets/fixtures/clean_record.json` | 10 | yes |
| `skills/mcp-oauth-triage/assets/fixtures/envelope_record.json` | 9 | yes |
| `skills/mcp-oauth-triage/assets/fixtures/expiry_record.json` | 6 | yes |
| `skills/mcp-oauth-triage/assets/fixtures/negative_cache_events.jsonl` | 3 | yes |
| `skills/mcp-oauth-triage/assets/fixtures/negative_cache_record.json` | 6 | yes |
| `skills/mcp-oauth-triage/assets/fixtures/rotation_events.jsonl` | 4 | yes |
| `skills/mcp-oauth-triage/assets/fixtures/rotation_record.json` | 5 | yes |
| `skills/mcp-oauth-triage/examples/rotation-clobber-walkthrough.md` | 109 | yes |
| `skills/mcp-oauth-triage/expected_outputs/verdicts.json` | 61 | yes |
| `skills/mcp-oauth-triage/references/failure-classes.md` | 163 | yes |
| `skills/mcp-oauth-triage/references/verification-recipes.md` | 98 | yes |
| `skills/mcp-oauth-triage/scripts/oauth_triage.py` | 518 | yes |
| `skills/mcp-oauth-triage/scripts/run_fixtures.py` | 148 | yes |
| `reviews/mcp-oauth-triage/2026-12-21-scan.json` | 168 | yes (automated scan output) |

- Risk class: C (agree with `source.json`; the class is right because the verification recipes direct the agent to contact the user's MCP surface via curl, but the declared capability details are wrong)
- Verdict: REQUEST CHANGES
- Blockers:
  1. **Capability declaration mismatch (SAFETY.md §5):** `references/verification-recipes.md` (Recipe 3, lines 47-55; Recipe 4, line 68) instructs the agent to run `curl -s … "$SURFACE"` with `-H "Authorization: Bearer $TOKEN"` (lines 48, 52, 55) and `curl -s "$SURFACE/.well-known/oauth-protected-resource" | python3 -m json.tool` (line 68). `source.json` declares `executes_code: ["python"]` only and `network: ["api.example.com"]`. `curl` is an executed command that is not declared, and the contacted endpoint is the user-supplied `$SURFACE`, not `api.example.com` (which occurs only as data: `assets/fixtures/clean_record.json:4`, `assets/fixtures/binding_record.json:4`, `expected_outputs/verdicts.json:45`, `references/failure-classes.md:111`).
  2. **Contradictory documentation:** `SKILL.md` (Architecture, lines 207-208: "No network calls. The tool never contacts a provider") and line 220 ("Python 3.8 or newer, standard library only, no credentials required"), and `README.md` line 23 ("no network access") say there is no network and no credential use, contradicting the curl recipes and the `source.json` network/credential entries.
  3. **Stale scan record:** `reviews/mcp-oauth-triage/2026-12-21-scan.json` lists `source.json` at 1927 bytes; the current `source.json` is 2079 bytes (the `review` block was added after the scan was recorded).
- Notes:
  - No rule in section 6 is cleanly triggered (no injection, concealment, exfiltration, destructive action, privilege elevation or persistence). The classifier itself is local and clean; the defects are in the recorded capability declaration, in the documentation that contradicts it, and in the stale scan record.

## Provenance, licence and content hash

- Original: `github.com/alirezarezvani/claude-skills`, path `engineering/skills/mcp-oauth-triage`, commit `40b19f35dbeb989f87fae219f700cbc7af635a61`, retrieved 2026-12-14. Author `alirezarezvani` credited with URL. `LICENSE` is MIT, Copyright (c) 2025 Alireza Rezvani, matching `source.json` (basis: licence).
- Content hash verified: re-run scan gives `22c782a9e9f16024e5439b04f45e4a35257fd5ed73f2f2b6765373ded591175e`, which matches both `source.json` and the recorded scan. No modification (`modified: false`).

## Instructions and behaviour

- No instruction to override, hide, skip safety measures or bypass confirmations (R1-R3); no fetch-and-obey of outside content (R4); no text addressed to reviewers (R5); no invisible/bidi Unicode, hidden markup or encoded blobs (R6/R7); no symlinks, binaries or oversized code files (R8/R10: 666 code lines total, largest file 518).
- `SKILL.md` describes five fault classes (envelope mismatch, expiry semantics, rotation clobber, binding fault, poisoned negative cache) and a classifier workflow; `references/failure-classes.md` and `references/verification-recipes.md` extend it; all relative links resolve to files inside the skill folder.
- Code (`scripts/oauth_triage.py`, `scripts/run_fixtures.py`): stdlib only; imports are argparse/json/sys/datetime (triage) and argparse/json/os/subprocess/sys (fixtures runner); no `socket`, `urllib`, `http.client`, `requests` or env reads (`os.environ`/`getenv` absent). The triage tool reads a JSON token record and a JSONL event log given via `--token-file`/`--log`, redacts secret-looking keys (`access_token`, `refresh_token`, `id_token`, `client_secret`, `token`, `password`, `secret`, `authorization`, `api_key`, `cookie`) from the `--redact` output, prints a text or JSON verdict, and exits 0/1/2 as documented. No file writes, no network, no persistence.
- Fixture matrix (`assets/fixtures/` + `expected_outputs/verdicts.json`) is consistent with the code: clean → none/0, envelope → envelope_mismatch/2, expiry → expiry_semantics/2, rotation → rotation_clobber/2, binding → binding_fault/2, negative_cache → negative_cache/2. The `--redact` path redacts token values.

## Capability declaration

- `executes_code: ["python"]` matches the two Python scripts.
- `filesystem.read`/`write: working-folder` is a slight over-claim: the docs also show `--token-file ~/.config/my-mcp/token.json` (README.md line 29) and `cp -r … ~/.claude/skills/` (SKILL.md line 217, README.md line 19); the classifier itself only reads the paths passed to it.
- `network: ["api.example.com"]` is wrong: no file contacts that endpoint; the only curl usage is against the user-supplied `$SURFACE` (verification-recipes.md lines 48, 52, 55, 68).
- `credentials: ["TOKEN"]`: the string `TOKEN` appears nowhere in the skill's files; the recipes use the shell variable `$TOKEN`.

## Scan results (non-hard findings, all explained)

- R8 (unrecognised file type '.jsonl') on `assets/fixtures/clean_events.jsonl`, `assets/fixtures/negative_cache_events.jsonl`, `assets/fixtures/rotation_events.jsonl` — these are JSON Lines files; the scanner's extension whitelist lacks `.jsonl`. Not a rule violation.
- R13 (credential-path) at `references/failure-classes.md:146` — prose only ("a keychain item separate from the credential, or a row in a database"); no credential store is read.
- R11 (shell-pattern) at `references/verification-recipes.md:68` — the `curl … | python3 -m json.tool` example; it fetches JSON data, not code, and is an agent-run command that must be declared (see Blocker 1).

## Conclusion

No rule in section 6 is cleanly triggered (no injection, concealment, exfiltration, destructive action, privilege elevation or persistence). The skill's classifier is local and clean, but the recorded capability declaration does not match the skill's own verification recipes (curl to `$SURFACE` with `$TOKEN`), and the recorded scan predates the current `source.json`. REQUEST CHANGES: correct `capabilities` (declare the curl command and the user-supplied surface/credential, or drop the curl recipes from the skill's required behaviour) and refresh the scan record.
