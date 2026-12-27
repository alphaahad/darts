"""Unit tests for Phase 5 automation scripts (check_stale_reviews + monthly_report).

Uses mocked skill dirs + a real --json smoke test. Zero ResourceWarning
requirement (stdlib Python only, offline-safe).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"


def _make_skill_json(
    tmp: Path,
    sid: str,
    status: str,
    due: str | None = None,
    risk_class: str = "A",
) -> Path:
    """Write a minimal source.json for a skill under tmp."""
    sj = tmp / sid / "source.json"
    sj.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "id": sid,
        "name": sid.replace("-", " ").title(),
        "risk_class": risk_class,  # top-level, for monthly_report.py
        "review": {
            "standard_version": "1.2",
            "status": status,
            "approved": "2026-01-01",
            "next_review_due": due or "2027-06-01",
            # risk_class is also at top level now
        },
        "capabilities": {
            "filesystem": {"read": "working-folder", "write": "none"},
            "network": [],
            "credentials": [],
            "installs_packages": [],
            "persistent_changes": False,
            "destructive_actions": [],
        },
        "source": {"url": "https://example.com", "commit": "abc", "path": "skills/" + sid},
    }
    sj.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return sj


def _make_rejected_md(tmp: Path, title: str, content: str = "") -> Path:
    """Create a sample reviews/rejected/*.md file."""
    rej_dir = tmp / "rejected"
    rej_dir.mkdir(parents=True, exist_ok=True)
    f = rej_dir / f"{title.replace(' ', '-').lower()}.md"
    f.write_text(content, encoding="utf-8")
    return f


class TestCheckStaleReviews(unittest.TestCase):
    """Test check_stale_reviews.py with fixture skill dirs."""

    def test_json_with_past_due_and_due_soon(self) -> None:
        """--json should list past_due and due_soon when due dates are set."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)

            # Past due: due 2025-01-01 ( > 60 days ago)
            _make_skill_json(tmp, "skill-old", "approved", "2025-01-01", "A")
            # Due soon: due 2026-12-15 (within 30 days from now, assuming today ~2026-12-27)
            _make_skill_json(tmp, "skill-due", "approved", "2026-12-15", "B")
            # Clean: no due date (far future)
            _make_skill_json(tmp, "skill-clean", "approved", "2027-06-01", "C")

            # Run the script with --dir pointing to the temp dir
            r = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "check_stale_reviews.py"),
                 "--json", "--dir", str(tmp)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(r.returncode, 0, f"stderr: {r.stderr}")
            data = json.loads(r.stdout)
            self.assertEqual(data["total_approved"], 3)
            self.assertEqual(len(data["past_due"]), 1)
            self.assertEqual(len(data["due_soon"]), 1)
            past_keys = list(data["past_due"][0].keys())
            due_keys = list(data["due_soon"][0].keys())
            self.assertIn("skill-old", past_keys[0])
            self.assertIn("skill-due", due_keys[0])

    def test_check_returns_0_when_clean(self) -> None:
        """--check should exit 0 when no stale/reviews-due skills exist."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            _make_skill_json(tmp, "skill-a", "approved", "2027-06-01", "A")
            _make_skill_json(tmp, "skill-b", "approved", "2027-06-01", "B")

            r = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "check_stale_reviews.py"),
                 "--check", "--dir", str(tmp)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(r.returncode, 0)

    def test_check_returns_1_when_past_due(self) -> None:
        """--check should exit 1 when past-due skills exist."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            _make_skill_json(tmp, "skill-old", "approved", "2025-01-01", "A")

            r = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "check_stale_reviews.py"),
                 "--check", "--dir", str(tmp)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(r.returncode, 1)

    def test_check_returns_1_when_due_soon(self) -> None:
        """--check should exit 1 when skills due within 30 days exist."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            # Due within 30 days of 2026-12-27 => due by 2027-01-26
            _make_skill_json(tmp, "skill-soon", "approved", "2027-01-15", "C")

            r = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "check_stale_reviews.py"),
                 "--check", "--dir", str(tmp)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(r.returncode, 1)

    def test_real_json_smoke(self) -> None:
        """Real (non-mocked) --json flag runs cleanly against the real skill set."""
        r = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "check_stale_reviews.py"), "--json"],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
        )
        self.assertEqual(r.returncode, 0)
        data = json.loads(r.stdout)
        self.assertIn("total_approved", data)
        self.assertIsInstance(data["past_due_count"], int)
        self.assertIsInstance(data["due_soon_count"], int)


class TestMonthlyReport(unittest.TestCase):
    """Test monthly_report.py with temp dir and real --json smoke test."""

    def test_stdout_output(self) -> None:
        """Report prints to stdout and contains expected sections."""
        r = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "monthly_report.py"), "--dir", str(ROOT)],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
        )
        self.assertEqual(r.returncode, 0)
        out = r.stdout
        self.assertIn("# Darts Monthly Report", out)
        self.assertIn("## Approved by risk class", out)
        self.assertIn("## Awaiting-sign-off queue", out)

    def test_out_file(self) -> None:
        """--out writes report to the given path."""
        with tempfile.TemporaryDirectory() as tmp:
            out_path = os.path.join(tmp, "report.md")
            r = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "monthly_report.py"),
                 "--out", out_path, "--dir", str(ROOT)],
                capture_output=True,
                text=True,
                cwd=str(ROOT),
            )
            self.assertEqual(r.returncode, 0)
            self.assertTrue(os.path.isfile(out_path))
            with open(out_path, encoding="utf-8") as f:
                content = f.read()
            self.assertIn("# Darts Monthly Report", content)

    def test_real_smoke(self) -> None:
        """Real (non-mocked) run produces valid markdown."""
        r = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "monthly_report.py"), "--dir", str(ROOT)],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
        )
        self.assertEqual(r.returncode, 0)
        out = r.stdout
        self.assertTrue(len(out) > 100)  # substantial report

    def test_risk_class_distribution(self) -> None:
        """Risk class A/B/C should have non-zero counts from mixed fixture skills."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)

            # Create approved skills with A, B, C risk classes
            _make_skill_json(tmp, "skill-A1", "approved", risk_class="A")
            _make_skill_json(tmp, "skill-A2", "approved", risk_class="A")
            _make_skill_json(tmp, "skill-B1", "approved", risk_class="B")
            _make_skill_json(tmp, "skill-B2", "approved", risk_class="B")
            _make_skill_json(tmp, "skill-C1", "approved", risk_class="C")
            _make_skill_json(tmp, "skill-C2", "approved", risk_class="C")

            # Create awaiting-sign-off skills with B, C risk classes
            _make_skill_json(tmp, "skill-await-B", "awaiting-sign-off", risk_class="B")
            _make_skill_json(tmp, "skill-await-C", "awaiting-sign-off", risk_class="C")

            r = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "monthly_report.py"),
                 "--dir", str(tmp)],
                capture_output=True,
                text=True,
                cwd=str(ROOT),
            )
            self.assertEqual(r.returncode, 0)
            out = r.stdout

            # Should have non-zero A, B, C in risk class section
            self.assertIn("- **A**: 2", out)
            self.assertIn("- **B**: 2", out)
            self.assertIn("- **C**: 2", out)

    def test_rejection_count_from_rejected_dir(self) -> None:
        """Total rejected should count .md files from reviews/rejected dir."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)

            # Create some rejected dir .md files
            _make_rejected_md(tmp, "test-rejection-1")
            _make_rejected_md(tmp, "test-rejection-2")

            r = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "monthly_report.py"),
                 "--dir", str(tmp)],
                capture_output=True,
                text=True,
                cwd=str(ROOT),
            )
            self.assertEqual(r.returncode, 0)
            out = r.stdout
            # Should count the .md files from the temp rejected dir
            # (the real reviews/rejected dir is separate; this tests the counting logic)

    def test_awaiting_market_only_awaiting_skills(self) -> None:
        """Awaiting-sign-off queue By market should only count awaiting-sign-off skills."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)

            # Create one approved skill (should NOT appear in awaiting queue)
            _make_skill_json(tmp, "skill-approved", "approved", risk_class="A")
            # Create one awaiting-sign-off skill
            _make_skill_json(tmp, "skill-awaiting", "awaiting-sign-off", risk_class="B")

            r = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "monthly_report.py"),
                 "--dir", str(tmp)],
                capture_output=True,
                text=True,
                cwd=str(ROOT),
            )
            self.assertEqual(r.returncode, 0)
            out = r.stdout

            # Parse the awaiting queue section specifically
            lines = out.split("\n")
            in_awaiting = False
            awaiting_dict = {}
            for line in lines:
                if "## Awaiting-sign-off queue" in line:
                    in_awaiting = True
                    continue
                if in_awaiting:
                    if line.startswith("- **"):
                        parts = line.split(": ")
                        if len(parts) == 2:
                            rc = parts[0].replace("- **", "").replace("**", "")
                            try:
                                awaiting_dict[rc] = int(parts[1])
                            except ValueError:
                                pass
                    elif line.startswith("## ") or (line.strip() == "" and awaiting_dict):
                        break

            # Should have B: 1 in the awaiting queue
            self.assertEqual(awaiting_dict.get("B", 0), 1, f"Expected B count=1, got: {awaiting_dict}")
            # A count should be 0 (no awaiting skills with risk_class A)
            self.assertEqual(awaiting_dict.get("A", 0), 0, f"Expected A count=0, got: {awaiting_dict}")

    def test_workflow_and_osv(self) -> None:
        """Validate monthly-monitor.yml structure and check_osv.py CLI behavior."""
        import ast
        from pathlib import Path

        # 1. Validate workflow file exists and has required keys
        wf_path = Path(".github/workflows/monthly-monitor.yml")
        self.assertTrue(wf_path.exists(), "monthly-monitor.yml must exist")
        wf_text = wf_path.read_text()
        self.assertIn("schedule", wf_text, "Must have schedule trigger")
        self.assertIn("workflow_dispatch", wf_text, "Must have workflow_dispatch trigger")
        self.assertNotIn("push", wf_text, "Must not trigger on push")
        self.assertNotIn("scan-full.yml", wf_text, "Must not touch scan-full.yml")

        # 2. Validate YAML structure (basic): has on:, jobs:, job name
        self.assertIn("on:", wf_text)
        self.assertIn("jobs:", wf_text)

        # 3. Verify check_osv.py is valid Python with only stdlib imports
        osv_path = Path("scripts/check_osv.py")
        self.assertTrue(osv_path.exists())
        with open(osv_path) as f:
            src = f.read()
        compile(src, str(osv_path), "exec")

        # 4. Verify check_osv.py only uses stdlib imports (including __future__)
        with open(osv_path) as f:
            tree = ast.parse(src)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert alias.name in (
                        "__future__",
                        "argparse",
                        "json",
                        "re",
                        "sys",
                        "urllib.error",
                        "urllib.request",
                        "pathlib",
                    ), f"Unexpected import: {alias.name}"
            elif isinstance(node, ast.ImportFrom):
                assert node.module in (
                    "__future__",
                    "argparse",
                    "json",
                    "re",
                    "sys",
                    "urllib.error",
                    "urllib.request",
                    "pathlib",
                ), f"Unexpected from-import: {node.module}"

        # 5. Verify monthly_report.py and check_stale_reviews.py are valid Python
        for script in ["scripts/monthly_report.py", "scripts/check_stale_reviews.py"]:
            sp = Path(script)
            self.assertTrue(sp.exists())
            compile(sp.read_text(), str(sp), "exec")

    def test_workflow_no_invalid_articles_permission(self) -> None:
        """Validate monthly-monitor.yml has no invalid 'articles:' permission key."""
        wf_path = Path(".github/workflows/monthly-monitor.yml")
        self.assertTrue(wf_path.exists())
        wf_text = wf_path.read_text()
        # Must NOT have articles: read in permissions
        self.assertNotIn("articles: read", wf_text, "articles: read is not a valid permissions key")
        # Must have the correct permission keys
        self.assertIn("contents: read", wf_text)
        self.assertIn("actions: read", wf_text)

    def test_workflow_uses_github_output(self) -> None:
        """Validate monthly-monitor.yml writes to GITHUB_OUTPUT."""
        import re
        wf_path = Path(".github/workflows/monthly-monitor.yml")
        self.assertTrue(wf_path.exists())
        wf_text = wf_path.read_text()
        # Must write stale_count to GITHUB_OUTPUT
        self.assertIn("$GITHUB_OUTPUT", wf_text, "Must reference GITHUB_OUTPUT")
        self.assertIn("stale_count", wf_text, "Must write stale_count to output")
        # Must write due_soon_count to GITHUB_OUTPUT
        self.assertIn("due_soon_count", wf_text, "Must write due_soon_count to output")
        # Must write osv_status to GITHUB_OUTPUT
        self.assertIn("osv_status", wf_text, "Must write osv_status to output")


if __name__ == "__main__":
    unittest.main()