#!/usr/bin/env python3
"""Pull-request triage for community skill submissions (roadmap Horizon 3.3).

Produces a reviewer checklist as Markdown. It is advisory only: it never approves
a skill, never edits anything and never runs code from the pull request.

Trust model (see .github/workflows/pr-skill-triage.yml):
  * this script and every script it imports come from the TRUSTED base checkout;
  * the pull request tree (--pr-root) is read as data only: files are opened and
    hashed, never imported or executed;
  * the list of changed files and commits comes from the GitHub API as JSON.

    python scripts/pr_triage.py --pr-root pr --files files.json --commits commits.json --out triage-comment.md

`files.json` is the GitHub `pulls/{n}/files` array (`filename`, `status`),
`commits.json` the `pulls/{n}/commits` array (`sha`, `commit.message`).
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import audit_r23  # noqa: E402
import scan_skill  # noqa: E402
import source_concentration as conc  # noqa: E402
import validate_skills  # noqa: E402

MARKER = "<!-- darts-pr-triage -->"
PROTECTED = (
    ".github/workflows/scan-full.yml", "SAFETY.md", "CREDITS.md", "SECURITY.md",
    "schema/", "signatures/", "keys/", "scripts/scan_skill.py", "scripts/sign_registry.py",
)
GENERATED = ("TAXONOMY.md", "FLOW.md", ".claude-plugin/marketplace.json")
REGULATED = ("health", "legal", "finance")
CLASS_RANK = {"A": 0, "B": 1, "C": 2}
SIGNED_OFF = re.compile(r"^Signed-off-by: .+ <[^<>\s]+@[^<>\s]+>\s*$", re.M)
MAX_COMMENT = 60000


def md_safe(value, limit: int = 120) -> str:
    """Neutralise PR-controlled text before it goes into a comment (no mentions, links, HTML)."""
    s = re.sub(r"[`\r\n\t]+", " ", str(value))
    s = re.sub(r"[<>\[\]()|]", "", s).replace("@", "@\u200b")
    return s.strip()[:limit]


class Item:
    __slots__ = ("level", "text")

    def __init__(self, level: str, text: str):
        self.level, self.text = level, text


def skill_ids(files: list[dict]) -> tuple[list[str], list[str]]:
    """(touched skill ids that still exist, ids that were removed entirely)."""
    touched: dict[str, bool] = {}
    for f in files:
        parts = f.get("filename", "").split("/")
        if len(parts) >= 3 and parts[0] == "skills":
            removed = f.get("status") == "removed"
            touched[parts[1]] = touched.get(parts[1], True) and removed
    return sorted(i for i, rm in touched.items() if not rm), sorted(i for i, rm in touched.items() if rm)


def check_commits(commits: list[dict]) -> list[Item]:
    unsigned = [c.get("sha", "")[:8] for c in commits if not SIGNED_OFF.search((c.get("commit") or {}).get("message", ""))]
    if not commits:
        return [Item("INFO", "No commits were provided to check for DCO sign-off.")]
    if unsigned:
        return [Item("FAIL", f"{len(unsigned)} of {len(commits)} commits lack a `Signed-off-by` line "
                             f"(`git commit -s`): {', '.join('`' + u + '`' for u in unsigned[:8])}")]
    return [Item("PASS", f"All {len(commits)} commits are signed off (DCO).")]


def check_repo_files(files: list[dict]) -> list[Item]:
    items = []
    names = [f.get("filename", "") for f in files]
    protected = sorted(n for n in names if any(n == p or (p.endswith("/") and n.startswith(p)) for p in PROTECTED))
    if protected:
        items.append(Item("FAIL", "Touches protected policy/security files that only the maintainer changes: "
                                  + ", ".join(f"`{md_safe(p)}`" for p in protected[:10])))
    generated = sorted(n for n in names if n in GENERATED)
    if generated:
        items.append(Item("WARN", "Edits generated files by hand (they are rebuilt by scripts): "
                                  + ", ".join(f"`{g}`" for g in generated)))
    workflows = sorted(n for n in names if n.startswith(".github/workflows/") and n not in protected)
    if workflows:
        items.append(Item("WARN", "Changes CI workflows: " + ", ".join(f"`{md_safe(w)}`" for w in workflows[:6])))
    if not items:
        items.append(Item("PASS", "No protected, generated or workflow files touched."))
    return items


def load_record(skill_dir: Path):
    try:
        return json.loads((skill_dir / "source.json").read_text(encoding="utf-8")), None
    except FileNotFoundError:
        return None, "`source.json` is missing"
    except (OSError, json.JSONDecodeError) as exc:
        return None, f"`source.json` is unreadable: {md_safe(exc)}"


def triage_skill(sid: str, pr_root: Path, base_root: Path, schema: dict, files: list[dict]) -> list[Item]:
    sdir = pr_root / "skills" / sid
    existing = (base_root / "skills" / sid / "source.json").is_file()
    items: list[Item] = []
    rec, err = load_record(sdir)
    if err:
        return [Item("FAIL", err)]

    if rec.get("id") != sid:
        items.append(Item("FAIL", f"`source.json` id `{md_safe(rec.get('id'))}` does not match folder `{sid}`."))

    errors: list[str] = []
    validate_skills.validate(rec, schema, schema, "$", errors)
    items.append(Item("FAIL", f"Schema: {len(errors)} problem(s): " + "; ".join(md_safe(e, 90) for e in errors[:4]))
                 if errors else Item("PASS", "`source.json` validates against the schema."))

    status = (rec.get("review") or {}).get("status")
    if status == "approved" and not existing:
        items.append(Item("FAIL", "New skill is marked `approved`. Contributors cannot approve; it must be `awaiting-sign-off`."))
    elif existing:
        items.append(Item("WARN", "Modifies an already-approved skill: the content hash and review will need a maintainer re-check."))
    else:
        items.append(Item("PASS", "New skill is `awaiting-sign-off`."))

    scan = scan_skill.scan(sdir)
    if rec.get("content_sha256") != scan.get("content_sha256"):
        items.append(Item("FAIL", "`content_sha256` does not match the folder (run `python scripts/recompute_hashes.py`)."))
    else:
        items.append(Item("PASS", "`content_sha256` matches the folder."))
    hard = scan.get("hard_failures", 0)
    findings = scan.get("findings", [])
    if hard:
        rules = sorted({md_safe(f.get("rule", "?"), 8) for f in findings})
        items.append(Item("FAIL", f"Scanner: {hard} hard failure(s) ({', '.join(rules)}). Reject or fix before review."))
    elif findings:
        rules = sorted({md_safe(f.get("rule", "?"), 8) for f in findings})
        items.append(Item("WARN", f"Scanner: {len(findings)} finding(s) to read by hand ({', '.join(rules)})."))
    else:
        items.append(Item("PASS", "Scanner: no findings."))

    declared, suggested = rec.get("risk_class", "A"), scan.get("suggested_min_class", "A")
    if CLASS_RANK.get(suggested, 0) > CLASS_RANK.get(declared, 0):
        items.append(Item("FAIL", f"Declared risk class `{md_safe(declared, 4)}` is lower than the scanner's minimum `{suggested}`."))
    else:
        items.append(Item("PASS", f"Risk class `{md_safe(declared, 4)}` is consistent with the scanner (minimum `{suggested}`)."))

    lic = rec.get("license_file")
    if not lic or not (sdir / lic).is_file():
        items.append(Item("FAIL", "Declared `license_file` is missing from the folder."))
    else:
        lic_changed = existing and any(f.get("filename", "").startswith(f"skills/{sid}/")
                                       and Path(f["filename"]).name == Path(lic).name for f in files)
        items.append(Item("FAIL", "A licence file of an existing skill was modified; licences stay verbatim.")
                     if lic_changed else Item("PASS", f"Licence `{md_safe(rec.get('license'), 40)}` file present."))
    notice = rec.get("notice_file")
    if notice and not (sdir / notice).is_file():
        items.append(Item("FAIL", "Declared `notice_file` is missing."))

    if rec.get("modified"):
        ok = rec.get("changes_file") and (sdir / rec["changes_file"]).is_file()
        items.append(Item("PASS", "Modified skill records its changes in `CHANGES.md`.") if ok
                     else Item("FAIL", "`modified: true` but `CHANGES.md` is missing."))
    elif rec.get("changes_file"):
        items.append(Item("WARN", "`modified: false` but a `changes_file` is set."))

    src = rec.get("source") or {}
    if not re.fullmatch(r"[0-9a-f]{40}", src.get("commit") or ""):
        items.append(Item("WARN", "No pinned 40-character `source.commit` (fine only for the contributor's own work)."))

    cats = rec.get("categories") or {}
    markets = {c.split("/")[0] for c in [cats.get("primary", "")] + list(cats.get("also", []))}
    if markets & set(REGULATED):
        text = "".join(p.read_text(encoding="utf-8", errors="replace") for p in sdir.rglob("*")
                       if p.is_file() and p.suffix.lower() in (".md", ".txt"))
        items.append(Item("PASS", "Regulated market: professional-referral (R23) wording found.")
                     if audit_r23.BOUNDARY.search(text)
                     else Item("FAIL", "Regulated market (health/legal/finance) but no R23 non-advice / qualified-professional wording."))

    for key in ("checklist", "scan_report"):
        path = (rec.get("review") or {}).get(key)
        if path and not (pr_root / path).is_file():
            items.append(Item("WARN", f"`review.{key}` points to a file that is not in the PR."))
    return items


def concentration_note(new_ids: list[str], pr_root: Path, base_root: Path) -> list[Item]:
    base_counts: collections.Counter = collections.Counter()
    for sj in (base_root / "skills").glob("*/source.json"):
        try:
            d = json.loads(sj.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if (d.get("review") or {}).get("status") == "approved":
            base_counts[conc.source_key(d)] += 1
    added: collections.Counter = collections.Counter()
    for sid in new_ids:
        rec, _ = load_record(pr_root / "skills" / sid)
        if rec:
            added[conc.source_key(rec)] += 1
    if not added:
        return []
    total = sum(base_counts.values()) + sum(added.values())
    out = []
    for key, n_new in added.items():
        n = base_counts[key] + n_new
        share = n / total
        if key in conc.GRANDFATHERED and n > conc.GRANDFATHERED[key]:
            out.append(Item("WARN", f"If approved, `{md_safe(key)}` would grow past its grandfathered cap."))
        elif key not in conc.GRANDFATHERED and share > conc.CAP:
            out.append(Item("WARN", f"If approved, `{md_safe(key)}` would be {share:.1%} of the registry (cap {conc.CAP:.0%})."))
    return out


ICON = {"PASS": "PASS", "WARN": "WARN", "FAIL": "FAIL", "INFO": "INFO"}


def verdict(groups: list[list[Item]]) -> str:
    levels = {i.level for g in groups for i in g}
    return "FAIL" if "FAIL" in levels else "WARN" if "WARN" in levels else "PASS"


def render(pr_files, commits, per_skill: dict[str, list[Item]], removed: list[str], repo_items, commit_items, conc_items) -> str:
    groups = list(per_skill.values()) + [repo_items, commit_items, conc_items]
    v = verdict(groups)
    lines = [MARKER, "## Darts skill triage (automated, advisory)", "",
             f"**Overall: {v}** · {len(pr_files)} files · {len(commits)} commits · {len(per_skill)} skill folder(s) touched", "",
             "This checklist saves the maintainer time. It does **not** approve anything: every skill still needs a full "
             "human read and sign-off under [SAFETY.md](../blob/main/SAFETY.md). Nothing from this PR was executed.", "",
             "### Pull request"]
    for it in repo_items + commit_items + conc_items:
        lines.append(f"- **{ICON[it.level]}** {it.text}")
    if removed:
        lines.append(f"- **INFO** Removes skill folder(s): {', '.join('`' + md_safe(r) + '`' for r in removed[:10])}")
    for sid, items in per_skill.items():
        lines += ["", f"### `{md_safe(sid)}`"]
        lines += [f"- **{ICON[i.level]}** {i.text}" for i in items]
    if not per_skill:
        lines += ["", "No skill folders were changed in this PR."]
    lines += ["", "Next steps for contributors: fix every **FAIL**, read every **WARN**, then re-push. "
              "See [CONTRIBUTING.md](../blob/main/CONTRIBUTING.md)."]
    text = "\n".join(lines) + "\n"
    if len(text) > MAX_COMMENT:
        text = text[: MAX_COMMENT - 200] + "\n\n…truncated (comment size limit).\n"
    return text


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--pr-root", default=str(ROOT), help="checkout of the PR head (read as data)")
    ap.add_argument("--base-root", default=str(ROOT), help="trusted base checkout")
    ap.add_argument("--files", required=True)
    ap.add_argument("--commits", required=True)
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)

    pr_root, base_root = Path(args.pr_root), Path(args.base_root)
    files = json.loads(Path(args.files).read_text(encoding="utf-8"))
    commits = json.loads(Path(args.commits).read_text(encoding="utf-8"))
    schema = json.loads((base_root / "schema" / "source.schema.json").read_text(encoding="utf-8"))

    ids, removed = skill_ids(files)
    per_skill = {sid: triage_skill(sid, pr_root, base_root, schema, files) for sid in ids}
    new_ids = [i for i in ids if not (base_root / "skills" / i / "source.json").is_file()]
    text = render(files, commits, per_skill, removed, check_repo_files(files), check_commits(commits),
                  concentration_note(new_ids, pr_root, base_root))
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8", newline="\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
