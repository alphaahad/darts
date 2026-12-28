"""Deterministic frontend regression guards (CSP, cache-busting, copy, CSS)."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site" / "src"
TEMPLATES = SRC / "templates"
ASSETS = SRC / "assets"


class TestFrontendSanity(unittest.TestCase):
    def test_no_inline_styles_or_event_handlers_in_templates_and_js(self):
        for p in sorted(TEMPLATES.glob("*.html")):
            txt = p.read_text(encoding="utf-8")
            self.assertNotRegex(txt, r'\sstyle\s*=', f"Inline style= in {p.name}")
            self.assertNotRegex(txt, r'\son[a-z]+\s*=', f"Inline on*= handler in {p.name}")

        for p in sorted(ASSETS.glob("*.js")):
            # Strip /* ... */ block comments before scanning for HTML style= injection
            txt = re.sub(r"/\*.*?\*/", "", p.read_text(encoding="utf-8"), flags=re.S)
            self.assertNotRegex(txt, r'style\s*=\s*["\']', f"Inline HTML style= string in {p.name}")

    def test_assets_are_cache_busted(self):
        base = (TEMPLATES / "base.html").read_text(encoding="utf-8")
        for asset in ("site.css", "search.js", "site.js", "footer-dots.js", "favicon.svg"):
            self.assertIn(f"{asset}?v=$asset_v", base, f"Missing ?v= on {asset} in base.html")
        home = (TEMPLATES / "home.html").read_text(encoding="utf-8")
        self.assertIn("hero-mural.jpg?v=$asset_v", home)
        stats = (TEMPLATES / "stats.html").read_text(encoding="utf-8")
        self.assertIn("stats.js?v=$asset_v", stats)
        bs = (ROOT / "scripts" / "build_site.py").read_text(encoding="utf-8")
        self.assertIn("intro.js?v=", bs)

    def test_no_stale_privacy_copy_or_mojibake(self):
        stale = re.compile(r"(?i)(zero tracking|doesn['’]t count your visits|not tracked|once storage is connected)")
        moji = re.compile(r"(?:â€|âˆ’|Â·|Ã—|Ã©|â†|âœ)")
        files = list(TEMPLATES.glob("*.html")) + list(ASSETS.glob("*.css")) + list(ASSETS.glob("*.js")) + [ROOT / "scripts" / "build_site.py"]
        for p in files:
            txt = p.read_text(encoding="utf-8")
            self.assertIsNone(stale.search(txt), f"Stale privacy/status copy in {p.relative_to(ROOT)}")
            self.assertIsNone(moji.search(txt), f"Mojibake detected in {p.relative_to(ROOT)}")

    def test_critical_css_rules_present(self):
        css = (ASSETS / "site.css").read_text(encoding="utf-8")
        for needle in (
            ".stats-page", ".kpi-grid", ".daily-chart", ".funnel-progress",
            ".pack-card", ".pre-wrap", ".pre-copy", "overflow-x: auto",
            "min-height: 2.75rem", "body.drawer-open", "overflow-wrap: anywhere",
        ):
            self.assertIn(needle, css, f"Missing critical CSS rule: {needle}")


if __name__ == "__main__":
    unittest.main()
