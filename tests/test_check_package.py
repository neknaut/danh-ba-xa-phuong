"""Kiểm thử scripts/check_package.py bằng repo GIẢ trong thư mục tạm.

    python -m unittest discover -s tests
"""
import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import check_package as cp  # noqa: E402

SQUARE = {"type": "Polygon", "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]]}


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def fc(features):
    return json.dumps({"type": "FeatureCollection", "attribution": "© OpenStreetMap contributors, ODbL 1.0",
                       "features": features}, ensure_ascii=False)


class FakeRepo:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        r = self.root = Path(self.tmp.name)
        write_csv(r / "provinces.csv", ["province_code", "province_name"], [["99", "Thử"]])
        write_csv(r / "communes.csv", ["unit_code", "province_code"], [["99001", "99"], ["99002", "99"]])
        b = r / "boundaries"
        (b / "communes").mkdir(parents=True)
        (b / "provinces.geojson").write_text(fc([{"type": "Feature", "geometry": SQUARE,
                                                  "properties": {"province_code": "99"}}]), encoding="utf-8")
        (b / "communes" / "99-thu.geojson").write_text(fc([
            {"type": "Feature", "geometry": SQUARE, "properties": {"unit_code": c, "province_code": "99"}}
            for c in ("99001", "99002")]), encoding="utf-8")
        write_csv(b / "index.csv", ["level", "code", "area_km2"],
                  [["tinh", "99", "10"], ["xa", "99001", "4"], ["xa", "99002", "6"]])
        (r / "datapackage.json").write_text(json.dumps({"resources": [
            {"name": "idx", "path": "boundaries/index.csv", "format": "csv",
             "schema": {"fields": [{"name": "level"}, {"name": "code"}, {"name": "area_km2"}],
                        "primaryKey": ["level", "code"]}},
            {"name": "comm", "path": ["boundaries/communes/99-thu.geojson"], "format": "geojson"}]}),
            encoding="utf-8")
        (r / "CITATION.cff").write_text(
            'cff-version: 1.2.0\nmessage: "x"\ntitle: "x"\nauthors:\n  - name: "x"\nlicense: CC-BY-4.0\n'
            'version: "2026.12.23"\ndate-released: "2026-12-23"\n', encoding="utf-8")

    def run(self):
        errors = []
        cp.check_datapackage(self.root, errors)
        cp.check_boundaries(self.root, errors, self.root / "provinces.csv", self.root / "communes.csv")
        cp.check_citation(self.root, errors)
        return errors


class CheckPackageTest(unittest.TestCase):
    def setUp(self):
        self.repo = FakeRepo()
        self.addCleanup(self.repo.tmp.cleanup)

    def test_valid_repo_has_no_errors(self):
        self.assertEqual(self.repo.run(), [])

    def test_missing_resource_file(self):
        (self.repo.root / "boundaries" / "communes" / "99-thu.geojson").unlink()
        self.assertTrue(any("không thấy tệp" in e for e in self.repo.run()))

    def test_csv_header_mismatch(self):
        write_csv(self.repo.root / "boundaries" / "index.csv", ["level", "code"], [["tinh", "99"]])
        self.assertTrue(any("schema ghi" in e for e in self.repo.run()))

    def test_unknown_commune_code_and_missing_index_row(self):
        p = self.repo.root / "boundaries" / "communes" / "99-thu.geojson"
        p.write_text(p.read_text(encoding="utf-8").replace("99002", "99009"), encoding="utf-8")
        errors = self.repo.run()
        self.assertTrue(any("99009" in e and "không có trong danh mục" in e for e in errors))
        self.assertTrue(any("99002" in e and "không có hình" in e for e in errors))

    def test_citation_version_must_match_date(self):
        p = self.repo.root / "CITATION.cff"
        p.write_text(p.read_text(encoding="utf-8").replace('"2026.12.23"', '"1.0"'), encoding="utf-8")
        self.assertTrue(any("version" in e for e in self.repo.run()))

    def test_real_repo_passes(self):
        self.assertEqual(cp.run(), [])


if __name__ == "__main__":
    unittest.main()
