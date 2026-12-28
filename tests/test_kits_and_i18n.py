"""Tests for all 12 curated kits and 15 multilingual starter landing pages."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KITS_DIR = ROOT / "kits"
TPL_DIR = ROOT / "site" / "src" / "templates"
I18N_DIR = ROOT / "site" / "src" / "i18n"

EXPECTED_KITS = {
    "everyday-digital-reset",
    "finding-work",
    "teacher-week",
    "running-a-charity",
    "smb-cash-flow",
    "security-review-starter",
    "regulated-professions",
    "solo-founder-launch",
    "academic-researcher",
    "real-estate-and-trades",
    "personal-finance-reset",
    "devops-incident-response",
}

EXPECTED_SEGMENTS = ("everyday", "job-seekers", "teachers")
EXPECTED_LANGS = ("es", "fr", "de", "hi", "pt")


class KitsTests(unittest.TestCase):
    def test_all_12_kits_valid_and_approved_only(self):
        found = {p.stem for p in KITS_DIR.glob("*.json")}
        self.assertTrue(EXPECTED_KITS.issubset(found), f"Missing kits: {EXPECTED_KITS - found}")
        for kf in sorted(KITS_DIR.glob("*.json")):
            data = json.loads(kf.read_text(encoding="utf-8"))
            self.assertEqual(data["id"], kf.stem)
            for req in ("id", "title", "segment", "job", "skills"):
                self.assertTrue(data.get(req), f"{kf.name} missing {req}")
            for sid in data["skills"]:
                sj = ROOT / "skills" / sid / "source.json"
                self.assertTrue(sj.is_file(), f"{kf.name}: missing skill {sid}")
                rec = json.loads(sj.read_text(encoding="utf-8"))
                self.assertEqual(rec["review"]["status"], "approved", f"{kf.name}: {sid} not approved")

    def test_all_kit_segments_have_landing_templates(self):
        for kf in sorted(KITS_DIR.glob("*.json")):
            seg = json.loads(kf.read_text(encoding="utf-8"))["segment"]
            self.assertTrue((TPL_DIR / f"for-{seg}.html").is_file(), f"Missing template for-{seg}.html")

    def test_build_site_nav_uses_dynamic_kit_count(self):
        src = (ROOT / "scripts" / "build_site.py").read_text(encoding="utf-8")
        self.assertIn("_kit_total", src)
        self.assertNotIn('"7 ready-to-use bundles"', src)


class I18nTests(unittest.TestCase):
    def test_meta_and_all_15_templates_exist_and_are_csp_clean(self):
        meta = json.loads((I18N_DIR / "meta.json").read_text(encoding="utf-8"))
        codes = {l["code"] for l in meta["languages"]}
        self.assertEqual(codes, {"en", *EXPECTED_LANGS})
        for seg in EXPECTED_SEGMENTS:
            self.assertIn(seg, meta["segments"])
            en_tpl = (TPL_DIR / f"for-{seg}.html").read_text(encoding="utf-8")
            self.assertIn("$lang_bar", en_tpl)
            for lang in EXPECTED_LANGS:
                self.assertIn(lang, meta["segments"][seg])
                p = I18N_DIR / lang / f"{seg}.html"
                self.assertTrue(p.is_file(), f"Missing translation: {p}")
                txt = p.read_text(encoding="utf-8")
                self.assertIn("$lang_bar", txt)
                self.assertIn("${root}kits/", txt)
                self.assertNotIn("http://", txt)
                self.assertNotIn("https://", txt)
                self.assertNotIn("style=", txt)
                self.assertFalse(re.search(r"\bon[a-z]+\s*=", txt, re.I))


if __name__ == "__main__":
    unittest.main()
