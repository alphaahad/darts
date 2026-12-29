"""Behavioral tests for scripts/check_live_health.py and scripts/check_proof_counts.py."""
from __future__ import annotations

import contextlib
import io
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_live_health  # noqa: E402
import check_proof_counts  # noqa: E402


class CheckLiveHealthTests(unittest.TestCase):
    def test_offline_json_mode_validates_real_payloads_and_exits_zero(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = check_live_health.main(["--json"])
        self.assertEqual(rc, 0)
        data = json.loads(buf.getvalue())
        self.assertTrue(data["offline_valid"])
        self.assertEqual(data["errors"], [])

    def test_json_mode_exits_nonzero_when_errors_present(self):
        buf = io.StringIO()
        with mock.patch.object(check_live_health, "run_offline_checks", return_value=["offline /api/health schema error: missing key"]), \
             contextlib.redirect_stdout(buf):
            rc = check_live_health.main(["--json"])
        self.assertEqual(rc, 1)
        data = json.loads(buf.getvalue())
        self.assertFalse(data["offline_valid"])
        self.assertEqual(len(data["errors"]), 1)

    def test_schema_validators_reject_invalid_payloads(self):
        self.assertTrue(check_live_health.validate_health_schema({"status": "down"}))
        self.assertTrue(check_live_health.validate_v1_root({"api_version": "v1"}))
        self.assertTrue(check_live_health.validate_v1_index({"total": "not-an-int"}))


class CheckProofCountsTests(unittest.TestCase):
    def test_proof_counts_snapshot_matches_reviews_dir(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = check_proof_counts.main(["--check"])
        self.assertEqual(rc, 0)
        actual = check_proof_counts.compute_counts(ROOT)
        self.assertGreater(actual["reports"], 0)
        self.assertGreater(actual["rejected"], 0)


if __name__ == "__main__":
    unittest.main()
