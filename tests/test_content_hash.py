"""Content hash stability: generated Python bytecode must never change content_sha256."""
from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "cli"))

import scan_skill  # noqa: E402
import recompute_hashes  # noqa: E402
import sign_registry  # noqa: E402
import darts  # noqa: E402


class ContentHashTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name) / "demo-skill"
        (self.folder / "scripts").mkdir(parents=True)
        (self.folder / "SKILL.md").write_text("# Demo skill\n\nDo the thing.\n", encoding="utf-8")
        (self.folder / "scripts" / "run.py").write_text("print('hi')\n", encoding="utf-8")
        (self.folder / "source.json").write_text('{"id": "demo-skill"}\n', encoding="utf-8")
        raw = b"SKILL.md\0# Demo skill\n\nDo the thing.\n\0scripts/run.py\0print('hi')\n\0"
        self.expected = hashlib.sha256(raw).hexdigest()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_hash_ignores_pycache_and_bytecode(self) -> None:
        self.assertEqual(scan_skill.scan(self.folder)["content_sha256"], self.expected)
        self.assertEqual(recompute_hashes.actual_hash(self.folder), self.expected)
        self.assertEqual(sign_registry.skill_folder_hash(self.folder), self.expected)
        self.assertEqual(darts.skill_folder_hash(self.folder), self.expected)

        cache = self.folder / "scripts" / "__pycache__"
        cache.mkdir()
        (cache / "run.cpython-312.pyc").write_bytes(b"\xcb\x00\x00\x00bytecode")
        (cache / "run.cpython-312.pyo").write_bytes(b"old bytecode")
        (self.folder / "stray.pyc").write_bytes(b"stray bytecode")
        (self.folder / "stray.pyo").write_bytes(b"stray old bytecode")

        self.assertEqual(scan_skill.scan(self.folder)["content_sha256"], self.expected)
        self.assertEqual(recompute_hashes.actual_hash(self.folder), self.expected)
        self.assertEqual(sign_registry.skill_folder_hash(self.folder), self.expected)
        self.assertEqual(darts.skill_folder_hash(self.folder), self.expected)

    def test_hash_still_changes_for_real_content(self) -> None:
        (self.folder / "SKILL.md").write_text("# Demo skill\n\nDo another thing.\n", encoding="utf-8")
        self.assertNotEqual(scan_skill.scan(self.folder)["content_sha256"], self.expected)


if __name__ == "__main__":
    unittest.main()
