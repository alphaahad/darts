"""Tests for the community PR triage bot (scripts/pr_triage.py and its two workflows)."""
import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import pr_triage as pt  # noqa: E402
import scan_skill  # noqa: E402

SCHEMA = json.loads((ROOT / "schema" / "source.schema.json").read_text(encoding="utf-8"))
SIGNED = "feat: add skill\n\nSigned-off-by: Ada Lovelace <ada@example.org>"


def make_pr(tmp: Path, sid="community-demo", mutate=None, extra_text=""):
    """A PR tree containing one new awaiting-sign-off skill derived from a real small skill."""
    src = ROOT / "skills" / "4x4"
    dst = tmp / "skills" / sid
    shutil.copytree(src, dst)
    if extra_text:
        with open(dst / "SKILL.md", "a", encoding="utf-8") as fh:
            fh.write("\n" + extra_text + "\n")
    rec = json.loads((dst / "source.json").read_text(encoding="utf-8"))
    rec["id"] = sid
    rec["review"] = {"standard_version": "1.2", "status": "awaiting-sign-off", "ai_assisted": True,
                     "scan_report": f"reviews/{sid}/2026-12-28-scan.json", "sandbox_report": None,
                     "checklist": f"reviews/{sid}/2026-12-28-checklist.md",
                     "approved": None, "next_review_due": None}
    if mutate:
        mutate(rec, dst)
    rec["content_sha256"] = rec.get("content_sha256_override") or scan_skill.scan(dst)["content_sha256"]
    rec.pop("content_sha256_override", None)
    (dst / "source.json").write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    return dst


def files_for(sid, *extra):
    base = [{"filename": f"skills/{sid}/{n}", "status": "added"} for n in ("SKILL.md", "source.json", "LICENSE")]
    return base + [{"filename": n, "status": "modified"} for n in extra]


def levels(items):
    return [i.level for i in items]


def triage(tmp, sid="community-demo", files=None):
    return pt.triage_skill(sid, tmp, ROOT, SCHEMA, files or files_for(sid))


class SkillChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def test_clean_new_skill_has_no_failures(self):
        make_pr(self.tmp)
        items = triage(self.tmp)
        self.assertNotIn("FAIL", levels(items), [i.text for i in items])
        self.assertIn("awaiting-sign-off", " ".join(i.text for i in items))
        # review records referenced by source.json but absent from the PR are a warning, not a failure
        self.assertTrue(any(i.level == "WARN" and "review.checklist" in i.text for i in items))

    def test_missing_review_record_paths_fail_schema(self):
        make_pr(self.tmp, mutate=lambda r, d: r["review"].update(checklist=None))
        self.assertTrue(any(i.level == "FAIL" and "checklist" in i.text for i in triage(self.tmp)))

    def test_contributor_cannot_mark_approved(self):
        make_pr(self.tmp, mutate=lambda r, d: r["review"].update(status="approved", approved="2026-12-28"))
        items = triage(self.tmp)
        self.assertTrue(any(i.level == "FAIL" and "cannot approve" in i.text for i in items))

    def test_wrong_hash_fails(self):
        make_pr(self.tmp, mutate=lambda r, d: r.update(content_sha256_override="0" * 64))
        self.assertTrue(any(i.level == "FAIL" and "content_sha256" in i.text for i in triage(self.tmp)))

    def test_missing_licence_file_fails(self):
        make_pr(self.tmp, mutate=lambda r, d: (d / r["license_file"]).unlink())
        self.assertTrue(any(i.level == "FAIL" and "license_file" in i.text for i in triage(self.tmp)))

    def test_id_must_match_folder(self):
        make_pr(self.tmp, mutate=lambda r, d: r.update(id="something-else"))
        self.assertTrue(any(i.level == "FAIL" and "does not match folder" in i.text for i in triage(self.tmp)))

    def test_schema_errors_reported(self):
        make_pr(self.tmp, mutate=lambda r, d: r.pop("capabilities"))
        self.assertTrue(any(i.level == "FAIL" and i.text.startswith("Schema") for i in triage(self.tmp)))

    def test_missing_source_json(self):
        (self.tmp / "skills" / "empty").mkdir(parents=True)
        items = pt.triage_skill("empty", self.tmp, ROOT, SCHEMA, [])
        self.assertEqual(levels(items), ["FAIL"])

    def test_regulated_market_needs_r23_wording(self):
        def mut(r, d):
            r["categories"]["primary"] = "finance/accounting"
        make_pr(self.tmp, mutate=mut)
        self.assertTrue(any(i.level == "FAIL" and "R23" in i.text for i in triage(self.tmp)))

    def test_regulated_market_with_wording_passes(self):
        def mut(r, d):
            r["categories"]["primary"] = "finance/accounting"
        make_pr(self.tmp, mutate=mut, extra_text="This is not financial advice. Consult a qualified accountant.")
        items = triage(self.tmp)
        self.assertTrue(any(i.level == "PASS" and "R23" in i.text for i in items))

    def test_modified_flag_needs_changes_file(self):
        make_pr(self.tmp, mutate=lambda r, d: r.update(modified=True, changes_file="CHANGES.md"))
        self.assertTrue(any(i.level == "FAIL" and "CHANGES.md" in i.text for i in triage(self.tmp)))

    def test_existing_skill_edit_warns_and_licence_edit_fails(self):
        shutil.copytree(ROOT / "skills" / "4x4", self.tmp / "skills" / "4x4")
        files = [{"filename": "skills/4x4/SKILL.md", "status": "modified"},
                 {"filename": "skills/4x4/LICENSE", "status": "modified"}]
        items = pt.triage_skill("4x4", self.tmp, ROOT, SCHEMA, files)
        self.assertTrue(any(i.level == "WARN" and "already-approved" in i.text for i in items))
        self.assertTrue(any(i.level == "FAIL" and "licence file" in i.text for i in items))


class RepoChecks(unittest.TestCase):
    def test_unsigned_commit_fails_and_signed_passes(self):
        bad = pt.check_commits([{"sha": "a" * 40, "commit": {"message": "no sign off"}}])
        good = pt.check_commits([{"sha": "b" * 40, "commit": {"message": SIGNED}}])
        self.assertEqual(levels(bad), ["FAIL"])
        self.assertEqual(levels(good), ["PASS"])

    def test_protected_files_fail(self):
        items = pt.check_repo_files([{"filename": ".github/workflows/scan-full.yml"}, {"filename": "SAFETY.md"},
                                     {"filename": "signatures/registry.json"}])
        self.assertEqual(items[0].level, "FAIL")
        self.assertIn("scan-full.yml", items[0].text)

    def test_generated_and_workflow_files_warn(self):
        items = pt.check_repo_files([{"filename": "TAXONOMY.md"}, {"filename": ".github/workflows/checks.yml"}])
        self.assertEqual(sorted(levels(items)), ["WARN", "WARN"])

    def test_plain_skill_files_pass(self):
        self.assertEqual(levels(pt.check_repo_files(files_for("x"))), ["PASS"])

    def test_skill_ids_and_removed(self):
        files = files_for("new-one") + [{"filename": "skills/gone/SKILL.md", "status": "removed"},
                                        {"filename": "README.md", "status": "modified"}]
        self.assertEqual(pt.skill_ids(files), (["new-one"], ["gone"]))

    def test_md_safe_blocks_mentions_links_and_html(self):
        out = pt.md_safe("@maintainer [click](http://evil) <img src=x>`code`\nnewline")
        for bad in ("[", "]", "(", ")", "<", ">", "`", "\n"):
            self.assertNotIn(bad, out)
        self.assertNotIn("@m", out)

    def test_verdict_and_render(self):
        per = {"demo": [pt.Item("PASS", "ok"), pt.Item("FAIL", "bad")]}
        text = pt.render([{}], [{}], per, [], [pt.Item("PASS", "x")], [pt.Item("PASS", "y")], [])
        self.assertTrue(text.startswith(pt.MARKER))
        self.assertIn("**Overall: FAIL**", text)
        self.assertIn("does **not** approve", text)
        self.assertEqual(pt.verdict([[pt.Item("PASS", "a")]]), "PASS")
        self.assertEqual(pt.verdict([[pt.Item("WARN", "a")]]), "WARN")

    def test_render_is_size_capped(self):
        per = {f"s{i}": [pt.Item("WARN", "x" * 300)] * 60 for i in range(40)}
        self.assertLessEqual(len(pt.render([], [], per, [], [], [], [])), pt.MAX_COMMENT)

    def test_main_end_to_end(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        make_pr(tmp)
        (tmp / "files.json").write_text(json.dumps(files_for("community-demo")), encoding="utf-8")
        (tmp / "commits.json").write_text(json.dumps([{"sha": "c" * 40, "commit": {"message": SIGNED}}]), encoding="utf-8")
        out = tmp / "out.md"
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()):
            rc = pt.main(["--pr-root", str(tmp), "--base-root", str(ROOT), "--files", str(tmp / "files.json"),
                          "--commits", str(tmp / "commits.json"), "--out", str(out)])
        self.assertEqual(rc, 0)
        text = out.read_text(encoding="utf-8")
        self.assertIn("`community-demo`", text)
        self.assertNotIn("Overall: FAIL", text)


class WorkflowSafety(unittest.TestCase):
    def wf(self, name):
        return (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")

    def test_triage_workflow_is_read_only_and_never_pull_request_target(self):
        t = self.wf("pr-skill-triage.yml")
        self.assertIn("pull_request:", t)
        self.assertNotIn("pull_request_target", t)
        for banned in ("contents: write", "pull-requests: write", "issues: write"):
            self.assertNotIn(banned, t)
        self.assertIn("python3 -I base/scripts/pr_triage.py", t)  # trusted scripts only
        self.assertNotIn("python3 pr/", t)
        self.assertNotIn("pr/scripts", t)
        self.assertEqual(t.count("persist-credentials: false"), 2)

    def test_comment_workflow_never_checks_out_pr_code(self):
        t = self.wf("pr-skill-triage-comment.yml")
        self.assertIn("workflow_run", t)
        self.assertNotIn("actions/checkout", t)
        self.assertNotIn("pull_request_target", t)
        self.assertIn("*[!0-9]*", t)            # PR number validated as digits
        self.assertIn("darts-pr-triage", t)      # file must carry our marker

    def test_scan_full_is_untouched_by_new_workflows(self):
        for n in ("pr-skill-triage.yml", "pr-skill-triage-comment.yml", "upstream-watch.yml"):
            self.assertNotIn("scan-full", self.wf(n).replace("Not related to scan-full.yml", ""))


if __name__ == "__main__":
    unittest.main()
