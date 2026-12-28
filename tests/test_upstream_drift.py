"""Offline tests for the upstream drift watch (scripts/check_upstream_drift.py)."""
import datetime as dt
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_upstream_drift as ud  # noqa: E402


def skill(sid, repo="acme/skills", path="skills/a", commit="1" * 40, retrieved="2026-12-01"):
    return {"id": sid, "repo": repo, "path": path, "commit": commit, "retrieved": retrieved}


def commit(sha, msg):
    return {"sha": sha, "commit": {"message": msg}}


class FakeUpstream:
    def __init__(self, commits, files):
        self.commits, self.files, self.calls = commits, files, []

    def __call__(self, url):
        self.calls.append(url)
        if "/commits?" in url:
            return self.commits
        sha = url.rsplit("/", 1)[1]
        if sha not in self.files:
            raise ud.UpstreamError("HTTP 404")
        return {"files": [{"filename": f} for f in self.files[sha]]}


class ClassifyTests(unittest.TestCase):
    def test_security_words_are_high(self):
        for msg in ("Security: patch path traversal", "bump dep for CVE-2026-1234", "Fix XSS in preview",
                    "stop leaking token in logs", "sanitize user input"):
            self.assertEqual(ud.classify(msg), "HIGH", msg)

    def test_plain_fix_is_info(self):
        for msg in ("fix: typo in README", "Fix(skill): wrong heading", "fixed broken link"):
            self.assertEqual(ud.classify(msg), "INFO", msg)

    def test_unrelated_is_ignored(self):
        self.assertIsNone(ud.classify("feat: add new example"))
        self.assertIsNone(ud.classify(""))

    def test_touches_path_prefix_not_substring(self):
        self.assertTrue(ud.touches("skills/a/SKILL.md", "skills/a"))
        self.assertTrue(ud.touches("skills/a", "skills/a"))
        self.assertFalse(ud.touches("skills/ab/SKILL.md", "skills/a"))
        self.assertTrue(ud.touches("anything.md", ""))  # repo-root skill


class SliceTests(unittest.TestCase):
    def test_every_repo_lands_in_exactly_one_slice(self):
        repos = [f"o/r{i}" for i in range(11)]
        seen = []
        for i in range(4):
            seen += ud.select_slice(repos, i, 4)
        self.assertEqual(sorted(seen), sorted(repos))
        self.assertEqual(len(seen), len(set(seen)))

    def test_slice_is_deterministic_and_wraps(self):
        repos = ["b/x", "a/y", "c/z", "d/w", "e/v"]
        self.assertEqual(ud.select_slice(repos, 1, 4), ud.select_slice(repos, 5, 4))

    def test_bad_slices_rejected(self):
        with self.assertRaises(ValueError):
            ud.select_slice(["a/b"], 0, 0)

    def test_repo_key(self):
        self.assertEqual(ud.repo_key("https://github.com/anthropics/skills"), "anthropics/skills")
        self.assertEqual(ud.repo_key("https://github.com/a/b.git"), "a/b")
        self.assertIsNone(ud.repo_key("https://gitlab.com/a/b"))
        self.assertIsNone(ud.repo_key(""))


class ScanTests(unittest.TestCase):
    def test_maps_security_commit_to_affected_skills_only(self):
        up = FakeUpstream(
            [commit("a" * 40, "security: harden parser"), commit("b" * 40, "feat: new thing")],
            {"a" * 40: ["skills/a/SKILL.md", "skills/zzz/x.md"]},
        )
        res = ud.scan_repo("acme/skills", [skill("one"), skill("two", path="skills/b")], up)
        self.assertEqual(len(res["findings"]), 1)
        f = res["findings"][0]
        self.assertEqual((f["severity"], f["affected"]), ("HIGH", ["one"]))
        self.assertTrue(f["url"].endswith("a" * 40))

    def test_commit_touching_no_pinned_path_is_dropped(self):
        up = FakeUpstream([commit("a" * 40, "Security fix")], {"a" * 40: ["docs/other.md"]})
        self.assertEqual(ud.scan_repo("acme/skills", [skill("one")], up)["findings"], [])

    def test_pinned_commit_itself_is_skipped(self):
        pinned = "9" * 40
        up = FakeUpstream([commit(pinned, "Security fix")], {pinned: ["skills/a/x"]})
        self.assertEqual(ud.scan_repo("acme/skills", [skill("one", commit=pinned)], up)["findings"], [])

    def test_since_uses_oldest_retrieved_date(self):
        up = FakeUpstream([], {})
        ud.scan_repo("acme/skills", [skill("one", retrieved="2026-12-20"), skill("two", retrieved="2026-12-05")], up)
        self.assertIn("since=2026-12-05T00:00:00Z", up.calls[0])

    def test_high_findings_sorted_before_info_and_detail_is_capped(self):
        commits = [commit(f"{i:040d}", "fix: tidy") for i in range(10)] + [commit("f" * 40, "CVE-2026-9999 patch")]
        files = {c["sha"]: ["skills/a/x"] for c in commits}
        up = FakeUpstream(commits, files)
        res = ud.scan_repo("acme/skills", [skill("one")], up, max_detail=3)
        self.assertEqual(len(res["findings"]), 3)
        self.assertEqual(res["findings"][0]["severity"], "HIGH")

    def test_fetch_failure_is_reported_not_raised(self):
        def boom(url):
            raise ud.UpstreamError("HTTP 403 for x")
        res = ud.scan_repo("acme/skills", [skill("one")], boom)
        self.assertEqual(res["findings"], [])
        self.assertIn("403", res["errors"][0])

    def test_detail_failure_keeps_other_findings(self):
        up = FakeUpstream(
            [commit("a" * 40, "Security fix A"), commit("b" * 40, "Security fix B")],
            {"b" * 40: ["skills/a/x"]},  # 'a' detail 404s
        )
        res = ud.scan_repo("acme/skills", [skill("one")], up)
        self.assertEqual([f["sha"] for f in res["findings"]], ["b" * 40])
        self.assertEqual(len(res["errors"]), 1)


class DigestTests(unittest.TestCase):
    def test_digest_lists_high_and_notes_read_only(self):
        res = [{"repo": "acme/skills", "skills": 2, "commits_seen": 5, "errors": [],
                "findings": [{"severity": "HIGH", "sha": "a" * 40, "subject": "Security | fix",
                              "url": "https://github.com/acme/skills/commit/" + "a" * 40, "affected": ["one", "two"]}]}]
        md = ud.render_digest(res, 1, 4, 9, dt.date(2026, 12, 28))
        self.assertIn("2026-12-28", md)
        self.assertIn("Nothing was changed", md)
        self.assertIn("Security \\| fix", md)
        self.assertIn("`one`, `two`", md)

    def test_empty_digest_says_none(self):
        md = ud.render_digest([], 0, 4, 0, dt.date(2026, 12, 28))
        self.assertEqual(md.count("None in this slice."), 2)


class RepoDataTests(unittest.TestCase):
    def test_real_registry_loads_third_party_only(self):
        skills = ud.load_skills(ROOT)
        self.assertGreater(len(skills), 1000)
        self.assertTrue(all(s["repo"].lower() != ud.FIRST_PARTY for s in skills))
        self.assertTrue(all(len(s["commit"]) == 40 for s in skills))

    def test_workflow_is_read_only_and_separate_from_scan_full(self):
        text = (ROOT / ".github" / "workflows" / "upstream-watch.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch", text)
        self.assertIn("cron:", text)
        self.assertIn("contents: read", text)
        for banned in ("contents: write", "pull-requests: write", "git push", "git commit", "gh pr"):
            self.assertNotIn(banned, text)
        self.assertNotIn("scan-full", text.replace("Not related to scan-full.yml", ""))


if __name__ == "__main__":
    unittest.main()
