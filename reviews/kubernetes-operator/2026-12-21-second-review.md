# Second review: `kubernetes-operator`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `skills/kubernetes-operator/LICENSE` | 21 | yes |
| `skills/kubernetes-operator/SKILL.md` | 243 | yes |
| `skills/kubernetes-operator/source.json` | 72 | yes (metadata only, per instructions) |
| `skills/kubernetes-operator/assets/crd_template.yaml` | 71 | yes |
| `skills/kubernetes-operator/assets/reconcile_skeleton.go` | 122 | yes |
| `skills/kubernetes-operator/references/crd_design.md` | 196 | yes |
| `skills/kubernetes-operator/references/operator_pattern.md` | 152 | yes |
| `skills/kubernetes-operator/references/reconcile_loop.md` | 210 | yes |
| `skills/kubernetes-operator/references/tooling_landscape.md` | 217 | yes |
| `skills/kubernetes-operator/scripts/crd_validator.py` | 134 | yes |
| `skills/kubernetes-operator/scripts/operator_capability_audit.py` | 150 | yes |
| `skills/kubernetes-operator/scripts/reconcile_lint.py` | 177 | yes |
| `reviews/kubernetes-operator/2026-12-21-scan.json` | 78 | yes (automated scan output) |

- Risk class: B (agree with `source.json`; caveat: kubectl usage in SKILL.md / `references/crd_design.md` / `references/operator_pattern.md` could imply Class C if cluster contact is counted)
- Verdict: REQUEST CHANGES
- Blockers:
  1. **Undeclared code file (SAFETY.md §5):** `assets/reconcile_skeleton.go` is Go source (the scanner classifies it as code), but `source.json` declares `executes_code: ["python"]`. The Go interpreter is missing from the declaration.
  2. **The Go skeleton does not compile:** `assets/reconcile_skeleton.go` references identifiers that are never imported or defined: `runtime.Scheme` (line 26, `Scheme *runtime.Scheme`), `appsv1.Deployment` (lines 84 and 119), and `rec` at line 108 (`r.Update(ctx, rec)`; no `rec` in scope). It also calls `r.Update(ctx, &cr)` (line 46) and `r.Update(ctx, rec)` (line 108) on the spec object, which contradicts the skill's own `reconcile_lint.py` `update_spec` rule and SKILL.md ("Never call `r.Update(ctx, &cr)` to update status. It uses the spec subresource, which the user owns."). The file header claims it "passes reconcile_lint.py", which is not true: `reconcile_lint.py`'s `update_spec` pattern (`r.Update(ctx, \w+)`) matches line 108 (`r.Update(ctx, rec)`).
  3. **Provenance mismatch in SKILL.md frontmatter:** `SKILL.md` lines 4-10 declare `context: fork`, `license: MIT`, `metadata.author: claude-code-skills` and `version: 2.9.0`, while `source.json` credits author `alirezarezvani` (https://github.com/alirezarezvani) and `LICENSE` says Copyright (c) 2025 Alireza Rezvani.
  4. **Stale scan record:** `reviews/kubernetes-operator/2026-12-21-scan.json` lists `source.json` at 1965 bytes; the current `source.json` is 2075 bytes (the `review` block was added after the scan was recorded).
- Notes:
  - No rule in section 6 is cleanly triggered (no injection, concealment, exfiltration, destructive action, privilege elevation or persistence). The Python tooling is local and clean; the defects are the undeclared Go file, the non-compiling Go skeleton, the frontmatter author mismatch, and the kubectl/scan-record caveats listed in the sections below.

## Provenance, licence and content hash

- Original: `github.com/alirezarezvani/claude-skills`, path `engineering/kubernetes-operator/skills/kubernetes-operator`, commit `40b19f35dbeb989f87fae219f700cbc7af635a61`, retrieved 2026-12-14. Author `alirezarezvani` credited with URL. `LICENSE` is MIT, Copyright (c) 2025 Alireza Rezvani, matching `source.json` (basis: licence).
- Content hash verified: re-run scan gives `9d9ffe10c5c1b6367e09009c5a0ea4a60902b4c6c3aac16360dab93ae66a5b78`, which matches `source.json` and the recorded scan. No modification (`modified: false`).

## Instructions and behaviour

- No instruction to override, hide, skip safety measures or bypass confirmations (R1-R3); no fetch-and-obey of outside content (R4); no text addressed to reviewers (R5); no invisible/bidi Unicode, hidden markup or encoded blobs (R6/R7); no symlinks, binaries or oversized code files (R8/R10: 583 code lines total).
- `SKILL.md` describes the three local tools (`crd_validator.py`, `reconcile_lint.py`, `operator_capability_audit.py`), CRD design rules, reconcile-loop principles and workflows; all relative links resolve to files inside the skill folder.
- Code: all three Python scripts are stdlib only (imports argparse/json/os/re/sys). `crd_validator.py` reads CRD YAML files/directories given via `--crd` (regex-based structural checks). `reconcile_lint.py` reads `.go` files given via `--controller` (regex heuristics). `operator_capability_audit.py` walks an operator directory and regex-scans `.go`/`.yaml`/`.yml`/`.md` files. None of them opens sockets, imports urllib/requests/http.client, reads environment variables, or writes files. No network, no persistence, no destructive actions.
- `assets/crd_template.yaml` is a template: it says "Fill in <PLACEHOLDERS>; remove these comments before applying" (group, kind, plural, singular, short) and, once filled, satisfies the validator's structural checks (status subresource, exactly one storage version, served version, typed schema, conditions, printer columns with Age, explicit scope and singular/listKind).

## Capability declaration

- `executes_code: ["python"]` matches the three Python scripts but misses the Go file `assets/reconcile_skeleton.go`.
- `network: []`, `credentials: []` are correct for the Python tools; the kubectl mentions (SKILL.md line 182 "Test in a kind cluster: kubectl apply -f config/samples/", `references/crd_design.md` line 170 "`kubectl apply --dry-run=server`", `references/operator_pattern.md` line 92 "User: kubectl delete myapp foo") imply cluster API contact that is not declared; see the Risk class caveat.

## Scan results

- 0 hits, 0 hard failures. Domains found: only `github.com` (from `source.json` provenance URLs). No secrets, no hidden content.

## Non-blocking observations

1. `reconcile_lint.py` does not implement every check listed in SKILL.md: the "No IsConditionTrue / SetCondition calls when conditions present in CRD" check and the "missing defer after a finalizer add" check are absent from its `CHECKS` list (it implements time.Sleep, update_spec, http-without-context, os.Exit, panic, log.Fatal, reconcile length > 80, finalizer add/remove pairing and missing requeue).
2. Both `source.json` descriptions are truncated mid-sentence ("…lints reconcile loops with reconcile_lint.py…"); this matches the pattern in sibling skills from the same upstream, so it is a record hygiene issue, not a new defect.

## Conclusion

No rule in section 6 is cleanly triggered (no injection, concealment, exfiltration, destructive action, privilege escalation or persistence). The Python tooling is local and clean, but the bundled Go skeleton is code that is neither declared in `executes_code` nor valid Go, and the SKILL.md frontmatter misattributes the author. REQUEST CHANGES: fix or remove the Go skeleton, add `go` to `executes_code`, align the frontmatter author, and refresh the scan record.
