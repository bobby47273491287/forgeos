import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class EditionTests(unittest.TestCase):
    def test_public_downloads(self):
        release = json.loads((ROOT / "scripts/release.json").read_text())
        pages = [(ROOT / "docs" / page).read_text(encoding="utf8")
                 for page in ("index.html", "install.html")]
        images = [release] + release["editions"]
        self.assertEqual(len({item["file"] for item in images}), 4)
        for item in images:
            for page in pages:
                self.assertIn("https://forgeos-studio.pages.dev/download/" + item["file"], page)
            self.assertIn(item["sha"], pages[1])
            self.assertRegex(item["sha"], r"^[0-9a-f]{64}$")
        for item in release["editions"]:
            sizes = release["sizes"] + [item["deltaSize"]]
            self.assertEqual(sum(row[2] for row in item["spans"]), item["size"])
            for part, start, length in item["spans"]:
                self.assertGreaterEqual(part, 0)
                self.assertGreaterEqual(start, 0)
                self.assertGreater(length, 0)
                self.assertLessEqual(start + length, sizes[part])
