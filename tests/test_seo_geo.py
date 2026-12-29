"""Behavioral tests for SEO, GEO (/llms.txt), JSON-LD, og:image, and IndexNow."""
from __future__ import annotations

import contextlib
import io
import json
import struct
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_site  # noqa: E402
import ping_indexnow  # noqa: E402


class SeoGeoTests(unittest.TestCase):
    def test_jsonld_helper_escapes_script_close_and_emits_valid_json(self):
        tag = build_site.jsonld_script({"@type": "SoftwareApplication", "name": "A</script><script>x"})
        self.assertNotIn("</script><script>", tag)
        self.assertIn("<\\/script>", tag)
        inner = tag.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0]
        parsed = json.loads(inner)
        self.assertEqual(parsed["@type"], "SoftwareApplication")

    def test_breadcrumb_ld_structure(self):
        ld = build_site.breadcrumb_ld([("Home", "https://darts.surf/"), ("Kits", "https://darts.surf/kits/")])
        self.assertEqual(ld["@type"], "BreadcrumbList")
        self.assertEqual(len(ld["itemListElement"]), 2)
        self.assertEqual(ld["itemListElement"][1]["position"], 2)

    def test_og_card_png_exists_and_is_1200x630(self):
        p = ROOT / "site" / "src" / "assets" / "og-card.png"
        self.assertTrue(p.is_file(), "og-card.png missing")
        raw = p.read_bytes()
        self.assertEqual(raw[:8], b"\x89PNG\r\n\x1a\n")
        w, h = struct.unpack(">II", raw[16:24])
        self.assertEqual((w, h), (1200, 630))

    def test_base_and_about_templates_have_og_image_and_faq(self):
        base = (ROOT / "site" / "src" / "templates" / "base.html").read_text(encoding="utf-8")
        self.assertIn('property="og:image"', base)
        self.assertIn('content="summary_large_image"', base)
        self.assertIn('name="twitter:image"', base)
        self.assertIn('type="application/atom+xml"', base)
        about = (ROOT / "site" / "src" / "templates" / "about.html").read_text(encoding="utf-8")
        self.assertIn("Frequently asked questions", about)

    def test_indexnow_key_and_dry_run_payload(self):
        key = ping_indexnow.load_key()
        self.assertGreaterEqual(len(key), 16)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ping_indexnow.main(["--dry-run", "--urls", "/", "/kits/"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["host"], "darts.surf")
        self.assertEqual(payload["keyLocation"], f"https://darts.surf/{key}.txt")
        self.assertEqual(payload["urlList"], ["https://darts.surf/", "https://darts.surf/kits/"])


if __name__ == "__main__":
    unittest.main()
