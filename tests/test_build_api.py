"""Kiểm tra API JSON tĩnh dựng từ dữ liệu thật trong repo (cần dist/offices.json từ build.py)."""
import json
import os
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
                           capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
        assert r.returncode == 0, r.stdout + r.stderr
        cls.root = Path(cls.tmp.name) / "v1"

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def load(self, rel):
        return json.loads((self.root / rel).read_text(encoding="utf-8"))

    def test_every_link_resolves(self):
        """Mọi `links` trong danh sách tỉnh, xã và cơ quan đều trỏ tới tệp có thật."""
        items = self.load("provinces.json") + self.load("communes.json")[:200]
        for t in self.load("office-types.json"):
            items += self.load(t["links"]["offices"])[:50]
            self.assertTrue((self.root / t["links"]["offices"]).exists())
        for it in items:
            for rel in it["links"].values():
                self.assertTrue((self.root / rel).exists(), rel)

    def test_province_commune_office_chain(self):
        provinces = self.load("provinces.json")
        self.assertEqual(len(provinces), 34)
        total = 0
        for p in provinces:
            communes = self.load(p["links"]["communes"])
            self.assertEqual(len(communes), p["commune_count"])
            self.assertTrue(all(c["province_code"] == p["code"] for c in communes))
            self.assertTrue(all(o["level"] == "province" for o in self.load(p["links"]["offices"])))
            total += len(communes)
        self.assertEqual(total, len(self.load("communes.json")))
        c = self.load("communes.json")[0]
        detail = self.load(c["links"]["self"])
        self.assertEqual(detail["province"]["code"], c["province_code"])
        for o in self.load(c["links"]["offices"]):
            self.assertEqual(o["commune_code"], c["code"])
            self.assertTrue(o["sources"])
            self.assertEqual(self.load(o["links"]["self"])["id"], o["id"])

    def test_villages_match_commune_and_province(self):
        """Danh sách tên thôn của xã khớp số trong xã, có loại, nguồn, và nằm trong danh sách tỉnh."""
        allv = self.load("villages.json")
        types = {t["code"] for t in self.load("village-types.json")}
        for v in allv:
            self.assertIn(v["type"], types)
            self.assertTrue(v["source"]["url"])
            self.assertEqual(v["full_name"].split(" ", 1)[0], v["type_name"].split(" ", 1)[0])
        key = lambda v: json.dumps(v, sort_keys=True, ensure_ascii=False)
        prov = {}
        for code in sorted({v["commune_code"] for v in allv}):
            c = self.load(f"communes/{code}.json")
            items = self.load(c["links"]["villages"])
            self.assertEqual(len(items), c["villages"]["count"])
            self.assertEqual(c["villages"]["items"], items)
            pc = c["province_code"]
            if pc not in prov:
                prov[pc] = {key(v) for v in self.load(f"provinces/{pc}/villages.json")}
            self.assertTrue(all(key(v) in prov[pc] for v in items))

    def test_quality_and_coverage(self):
        health = self.load("health.json")
        quality = self.load("quality.json")
        coverage = self.load("coverage.json")
        self.assertEqual(len(coverage), health["provinces"])
        for key in ("communes", "offices"):
            self.assertEqual(sum(r[key] for r in coverage), health[key])
        names = self.load("search/villages.json")
        self.assertEqual(quality["village_rows"], len(names))
        self.assertEqual(quality["compiled_list"], sum(r["provisional"] for r in names))

    def test_postal_and_history(self):
        sources = {r["id"] for r in self.load("sources.json")}
        self.assertIn("00004", [r["unit_code"] for r in self.load("postal/11120.json")["communes"]])
        self.assertTrue({"bkhcn-2334-2025", "bnv-10996-2025"} <= sources)
        record = self.load("mapping/communes/26248.json")
        self.assertEqual(record["pre_merger_status"], "unavailable")
        self.assertTrue(any(x["old_value"] == "Xã Trảng Bom" for x in record["changes"]))
        self.assertTrue(all(r["source_id"] in sources for r in self.load("changelog.json")))

    def test_neighbors_and_downloads(self):
        from zipfile import ZipFile
        from xml.etree import ElementTree
        for p in self.load("provinces.json"):
            code = p["code"]
            row = self.load(f"neighbors/{code}.json")
            for other in row["neighbors"]:
                self.assertIn(code, self.load(f"neighbors/{other}.json")["neighbors"])
            with ZipFile(self.root / f"export/{code}.xlsx") as z:
                xml = ElementTree.fromstring(z.read("xl/worksheets/sheet1.xml"))
                self.assertEqual(len(xml.findall(".//{*}row")), p["commune_count"] + 1)
            self.assertTrue(self.load(f"search/{code}.json"))

    def test_openapi_lists_index_paths(self):
        spec = self.load("openapi.json")
        self.assertEqual(spec["openapi"], "3.1.0")
        for rel in self.load("index.json")["links"].values():
            self.assertIn("/" + rel, spec["paths"])

    def test_openapi_documents_groups_and_fields(self):
        spec = self.load("openapi.json")
        tags = {t["name"] for t in spec["tags"]}
        ids = [item["get"]["operationId"] for item in spec["paths"].values()]
        self.assertEqual(len(ids), len(set(ids)))
        for path, item in spec["paths"].items():
            self.assertIn(item["get"]["tags"][0], tags, path)
            for p in item["get"].get("parameters", []):
                self.assertTrue(p.get("description") and p.get("example"), path)
        props = spec["components"]["schemas"]["Province"]["properties"]
        self.assertNotEqual(props["code"]["description"], props["name"]["description"])


if __name__ == "__main__":
    unittest.main()
