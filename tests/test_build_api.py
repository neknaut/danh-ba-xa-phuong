"""Kiểm tra API JSON tĩnh dựng từ dữ liệu thật trong repo (cần dist/offices.json từ build.py)."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


class BuildApi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (REPO / "dist" / "offices.json").exists():
            raise unittest.SkipTest("chưa có dist/offices.json")
        cls.tmp = tempfile.TemporaryDirectory()
        r = subprocess.run([sys.executable, str(REPO / "scripts" / "build_api.py"), cls.tmp.name],
                           capture_output=True, text=True, encoding="utf-8", env={"PYTHONUTF8": "1", **__import__("os").environ})
        assert r.returncode == 0, r.stdout + r.stderr
        cls.root = Path(cls.tmp.name) / "v1"

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def load(self, rel):
        return json.loads((self.root / rel).read_text(encoding="utf-8"))

    def test_province_commune_office_links(self):
        provinces = self.load("provinces.json")
        self.assertEqual(len(provinces), 34)
        total = 0
        for p in provinces:
            detail = self.load(f"provinces/{p['code']}.json")
            self.assertEqual(len(detail["communes"]), p["commune_count"])
            total += p["commune_count"]
            for o in detail["offices"]:
                self.assertEqual(o["level"], "tinh")
        self.assertEqual(total, len(self.load("communes.json")))
        c = self.load("communes.json")[0]
        one = self.load(f"communes/{c['code']}.json")
        self.assertEqual(one["province"]["code"], c["province_code"])
        for o in one["offices"]:
            self.assertEqual(o["commune_code"], c["code"])
            self.assertTrue(o["sources"])

    def test_index_lists_office_types(self):
        idx = self.load("index.json")
        for t in idx["office_types"]:
            self.assertTrue((self.root / "offices" / f"{t}.json").exists())


if __name__ == "__main__":
    unittest.main()
