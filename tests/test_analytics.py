"""Unit tests for cookieless aggregate analytics & funnels (zero network)."""
from __future__ import annotations

import json
import unittest
from unittest.mock import patch

from api import _analytics, event, mcp, metrics, v1


class TestAnalyticsPrivacyAndHelpers(unittest.TestCase):
    def test_clean_path_and_kind(self):
        self.assertEqual(_analytics.clean_path("/skills/pdf"), "/skills/pdf/")
        self.assertEqual(_analytics.clean_path("/SKILLS/PDF/?foo=bar"), "/skills/pdf/")
        self.assertEqual(_analytics.clean_path("/../../../etc/passwd"), "/other/")
        self.assertEqual(_analytics.path_kind("/"), "home")
        self.assertEqual(_analytics.path_kind("/skills/pdf/"), "skill")
        self.assertEqual(_analytics.path_kind("/kits/teachers/"), "kit")
        self.assertEqual(_analytics.path_kind("/for/teachers/"), "for")
        self.assertEqual(_analytics.path_kind("/clients/cursor/"), "client")
        self.assertEqual(_analytics.path_kind("/search/"), "search")

    def test_clean_referrer_domain_only(self):
        self.assertEqual(_analytics.clean_referrer("https://www.linkedin.com/feed/?x=secret"), "linkedin.com")
        self.assertEqual(_analytics.clean_referrer("https://darts.surf/skills/pdf/"), "internal")
        self.assertEqual(_analytics.clean_referrer(""), "direct")
        self.assertEqual(_analytics.clean_referrer("not a url"), "direct")

    def test_graceful_noop_without_env(self):
        with patch.dict("os.environ", {}, clear=True):
            self.assertFalse(_analytics.is_enabled())
            self.assertFalse(_analytics.record(["web:pv"], path="/"))
            summary = _analytics.fetch_summary(7)
            self.assertFalse(summary["enabled"])
            self.assertIn("UPSTASH_REDIS_REST_URL", summary["reason"])

    def test_event_payload_allowlist_and_funnel_fields(self):
        captured = []

        def fake_record(counters, **kwargs):
            captured.append((counters, kwargs))
            return True

        with patch.object(_analytics, "record", side_effect=fake_record):
            self.assertTrue(event.handle_payload({"event": "pv", "path": "/skills/runway-planner/", "ref": "https://linkedin.com/posts/123"}))
            self.assertTrue(event.handle_payload({"event": "click_download", "id": "runway-planner"}))
            self.assertTrue(event.handle_payload({"event": "click_kit_download", "id": "teachers"}))
            self.assertTrue(event.handle_payload({"event": "search", "query": "SHOULD BE IGNORED"}))
            self.assertFalse(event.handle_payload({"event": "evil_arbitrary_event"}))

        self.assertEqual(len(captured), 4)
        self.assertIn("web:pv:skill", captured[0][0])
        self.assertEqual(captured[0][1]["skill_view"], "runway-planner")
        self.assertEqual(captured[1][1]["skill_dl"], "runway-planner")
        self.assertEqual(captured[2][1]["kit_dl"], "teachers")
        # Raw free-text search query is never forwarded to storage
        self.assertEqual(captured[3][1], {})

    def test_fetch_summary_aggregates_funnels(self):
        # 7 days * 7 namespaces = 49 pipeline results; populate only the latest day (index 6)
        fake_res = [{"result": []} for _ in range(49)]
        base = 6 * 7
        fake_res[base + 0] = {"result": [
            "web:pv", "100", "web:search", "40", "web:pv:skill", "50",
            "web:click_download", "20", "web:click_copy_mcp", "5",
            "web:pv:kit", "10", "web:click_kit_download", "4",
            "mcp:init", "12", "mcp:find_dart", "20", "mcp:get_dart", "8", "mcp:find_zero", "2",
            "api:skills", "15",
        ]}
        fake_res[base + 1] = {"result": ["/skills/runway-planner/", "30"]}
        fake_res[base + 2] = {"result": ["linkedin.com", "60"]}
        fake_res[base + 3] = {"result": ["view:runway-planner", "30", "dl:runway-planner", "10", "mcp:runway-planner", "5"]}
        fake_res[base + 6] = {"result": ["claude-desktop", "9"]}

        with patch.object(_analytics, "is_enabled", return_value=True), \
             patch.object(_analytics, "_pipeline", return_value=fake_res):
            s = _analytics.fetch_summary(7)

        self.assertTrue(s["enabled"])
        self.assertEqual(s["kpis"]["pageviews"], 100)
        self.assertEqual(s["kpis"]["downloads"], 24)
        self.assertEqual(s["kpis"]["copies"], 5)
        self.assertEqual(s["kpis"]["mcp_calls"], 40)
        self.assertEqual(s["kpis"]["api_calls"], 15)
        self.assertEqual(s["funnels"]["web"][3]["count"], 25)
        self.assertEqual(s["funnels"]["mcp"][2]["pct"], 40.0)
        self.assertEqual(s["funnels"]["mcp_zero_rate_pct"], 10.0)
        self.assertEqual(s["funnels"]["kits"][1]["pct"], 40.0)
        self.assertEqual(s["top_referrers"][0]["key"], "linkedin.com")
        self.assertEqual(s["top_skills_mcp"][0]["key"], "runway-planner")
        self.assertEqual(s["top_mcp_clients"][0]["key"], "claude-desktop")

    def test_mcp_and_v1_import_analytics_cleanly(self):
        self.assertTrue(callable(mcp._track))
        self.assertTrue(callable(v1._track))
        self.assertTrue(callable(metrics.handler.do_GET))

    def test_event_origin_guard_rejects_foreign_vercel_preview(self):
        self.assertTrue(event._origin_ok({"origin": "https://darts.surf"}))
        self.assertTrue(event._origin_ok({"origin": "https://darts-git-main.vercel.app"}))
        self.assertFalse(event._origin_ok({"origin": "https://evil-app.vercel.app"}))
        self.assertFalse(event._origin_ok({"origin": "https://evil-darts.vercel.app"}))


if __name__ == "__main__":
    unittest.main()
