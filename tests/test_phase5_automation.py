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


def _make_skill_json(tmp: Path, sid: str, status: str, due: str | None = None) -> Path:
    """Write a minimal source.json for a skill under tmp."""
    sj = tmp / sid / "source.json"
    sj.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "id": sid,
        "name": sid.replace("-", " ").title(),
        "risk_class": "A",
        "review": {
            "standard_version": "1.2",
            "status": status,
            "approved": "2026-01-01",
            "next_review_due": due or "2027-06-01",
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


class TestCheckStaleReviews(unittest.TestCase):
    """Test check_stale_reviews.py with fixture skill dirs."""

    def test_json_with_past_due_and_due_soon(self) -> None:
        """--json should list past_due and due_soon when due dates are set."""
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)

            # Past due: due 2025-01-01 ( > 60 days ago)
            _make_skill_json(tmp, "skill-old", "approved", "2025-01-01")
            # Due soon: due 2026-12-15 (within 30 days from now, assuming today ~2026-12-27)
            _make_skill_json(tmp, "skill-due", "approved", "2026-12-15")
            # Clean: no due date (far future)
            _make_skill_json(tmp, "skill-clean", "approved", "2027-06-01")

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
            _make_skill_json(tmp, "skill-a", "approved", "2027-06-01")
            _make_skill_json(tmp, "skill-b", "approved")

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
            _make_skill_json(tmp, "skill-old", "approved", "2025-01-01")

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
            _make_skill_json(tmp, "skill-soon", "approved", "2027-01-15")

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


if __name__ == "__main__":
    unittest.main()
