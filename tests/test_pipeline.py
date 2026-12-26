"""Kiểm thử bằng dữ liệu GIẢ (tỉnh mã 99), không phải dữ liệu thật.

    python -m unittest discover -s tests
"""
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPTS = REPO / "scripts"
sys.path.insert(0, str(SCRIPTS))

FAKE_PDF_TEXT = """
                 Phụ lục I
   Stt   Mã số    Tên đơn vị hành chính                Tỉnh (thành phố)
    1    99001    Phường Mẫu Một                       Tỉnh Thử Nghiệm
    2    99002    Xã Mẫu Hai                           Tỉnh Thử Nghiệm
    3    99003    Đặc khu Mẫu Ba Tỉnh Thử Nghiệm
    4    99004    Xã Thành Mẫu Thành phố Kiểm Tra
5 99005 Phường Tỉnh Lộ Tp Thử Nghiệm Hai
"""

OFFICE_HEADER = None


def write(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


class Pipeline(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(SCRIPTS, self.tmp / "scripts")
        self.env = {**os.environ, "DBCQ_ROOT": str(self.tmp)}
        import common
        self.c = common
        write(self.tmp / "data/sources.csv", [{
            "source_id": "fake-src", "kind": "official_document", "issuer": "Thử nghiệm",
            "doc_number": "1/TB", "issued_date": "2025-06-25", "title": "Nguồn giả",
            "url": "https://example.gov.vn/a", "accessed_date": "2026-01-01", "notes": ""}],
            common.SOURCE_FIELDS)
        write(self.tmp / "data/units/base/provinces-2025-07-01.csv", [
            {"province_code": "99", "province_name": "Thử Nghiệm",
             "province_full_name": "Tỉnh Thử Nghiệm", "source_id": "fake-src"},
            {"province_code": "98", "province_name": "Thử Nghiệm Hai",
             "province_full_name": "Thành phố Thử Nghiệm Hai", "source_id": "fake-src"}], common.BASE_PROVINCE_FIELDS)
        (self.tmp / "data/offices").mkdir(parents=True)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_script(self, name, *args):
        return subprocess.run([sys.executable, str(self.tmp / "scripts" / name), *args],
                              env=self.env, capture_output=True, text=True)

    def office(self, **kw):
        row = {f: "" for f in self.c.OFFICE_FIELDS}
        row.update({"office_id": "99001-ubnd-1", "level": "xa", "province_code": "99",
                    "unit_code": "99001", "unit_name": "Mẫu Một", "office_type": "ubnd",
                    "address": "Số 1 đường A, phường Mẫu Một", "source_id": "fake-src",
                    "checked_date": "2026-01-02", "verification": "transcribed"})
        row.update(kw)
        return row

    def import_units(self, changes=None):
        txt = self.tmp / "fake.txt"
        txt.write_text(FAKE_PDF_TEXT, encoding="utf-8")
        r = self.run_script("importers/units_pdf.py", str(txt))
        if changes is not None:
            write(self.tmp / "data/units/changes.csv", changes, self.c.CHANGE_FIELDS)
        a = self.run_script("apply_changes.py")
        self.assertEqual(a.returncode, 0, a.stdout + a.stderr)
        return r

    def test_import_units_from_layout_text(self):
        r = self.import_units()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with open(self.tmp / "data/units/communes.csv", encoding="utf-8") as f:
            units = list(csv.DictReader(f))
        self.assertEqual([u["unit_code"] for u in units], ["99001", "99002", "99003", "99004", "99005"])
        self.assertEqual(units[4]["unit_name"], "Tỉnh Lộ")
        self.assertEqual(units[4]["province_code"], "98")
        self.assertEqual(units[2]["unit_type"], "Đặc khu")
        self.assertEqual(units[2]["unit_name"], "Mẫu Ba")
        self.assertEqual(units[0]["province_code"], "99")
        self.assertEqual(units[3]["province_code"], "")  # tỉnh chưa có mã
        self.assertIn("Thành phố Kiểm Tra", r.stdout)

    def test_changes_are_applied_with_english_names(self):
        ch = lambda **k: {**{f: "" for f in self.c.CHANGE_FIELDS}, "change_id": "c1", "effective_date": "2026-01-01",
                          "level": "xa", "code": "99002", "source_id": "fake-src", **k}
        self.import_units([ch(field="unit_type", old_value="Xã", new_value="Phường"),
                           ch(field="unit_full_name", old_value="Xã Mẫu Hai", new_value="Phường Mẫu Hai"),
                           ch(change_id="c2", effective_date="2099-01-01", field="unit_name",
                              old_value="Mẫu Hai", new_value="Tương Lai")])
        with open(self.tmp / "data/units/communes.csv", encoding="utf-8") as f:
            u = {r["unit_code"]: r for r in csv.DictReader(f)}
        self.assertEqual(u["99002"]["unit_type"], "Phường")
        self.assertEqual(u["99002"]["unit_name"], "Mẫu Hai")  # thay đổi tương lai chưa áp
        self.assertEqual(u["99002"]["full_name_en"], "Mau Hai Ward")
        self.assertEqual(u["99002"]["updated_by"], "c1")

    def test_change_with_wrong_old_value_fails(self):
        txt = self.tmp / "fake.txt"
        txt.write_text(FAKE_PDF_TEXT, encoding="utf-8")
        self.run_script("importers/units_pdf.py", str(txt))
        write(self.tmp / "data/units/changes.csv", [{**{f: "" for f in self.c.CHANGE_FIELDS},
              "change_id": "c1", "effective_date": "2026-01-01", "level": "xa", "code": "99002",
              "field": "unit_type", "old_value": "Phường", "new_value": "Xã", "source_id": "fake-src"}],
              self.c.CHANGE_FIELDS)
        r = self.run_script("apply_changes.py")
        self.assertEqual(r.returncode, 1)
        self.assertIn("giá trị cũ", r.stdout)

    def test_islands_are_marked_and_checked(self):
        self.import_units()
        isl = self.tmp / "data/units/islands.csv"
        write(isl, [{"unit_code": "99003", "unit_full_name": "Đặc khu Mẫu Ba", "province_code": "99",
                     "source_id": "fake-src"}], self.c.ISLAND_FIELDS)
        a = self.run_script("apply_changes.py")
        self.assertEqual(a.returncode, 0, a.stdout + a.stderr)
        with open(self.tmp / "data/units/communes.csv", encoding="utf-8") as f:
            u = {r["unit_code"]: r for r in csv.DictReader(f)}
        self.assertEqual((u["99003"]["is_island"], u["99003"]["island_source_id"]), ("true", "fake-src"))
        self.assertEqual(u["99002"]["is_island"], "")
        write(isl, [{"unit_code": "99003", "unit_full_name": "Xã Mẫu Ba", "province_code": "99",
                     "source_id": "fake-src"}], self.c.ISLAND_FIELDS)
        a = self.run_script("apply_changes.py")
        self.assertEqual(a.returncode, 1)
        self.assertIn("islands.csv", a.stdout)

    def test_valid_data_builds(self):
        self.import_units()
        write(self.tmp / "data/offices/99-thu-nghiem.csv", [
            self.office(),
            self.office(address="", latitude="21.1", longitude="105.8", checked_date="2026-01-03"),
            self.office(office_id="99-cong_an-1", level="tinh", unit_code="", unit_name="",
                        office_type="cong_an", phone="024 1234 5678"),
        ], self.c.OFFICE_FIELDS)
        r = self.run_script("build.py")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        data = json.loads((self.tmp / "dist/offices.json").read_text(encoding="utf-8"))
        o = next(x for x in data if x["office_id"] == "99001-ubnd-1")
        self.assertEqual(o["latitude"], "21.1")
        self.assertEqual(o["provenance"]["coordinates"]["checked_date"], "2026-01-03")
        self.assertEqual(o["provenance"]["address"]["checked_date"], "2026-01-02")
        self.assertEqual(o["address_full"], "Số 1 đường A, phường Mẫu Một, Tỉnh Thử Nghiệm")
        p = next(x for x in data if x["office_id"] == "99-cong_an-1")
        self.assertEqual(p["address_full"], "Số 1 đường A, phường Mẫu Một, Tỉnh Thử Nghiệm")

    def test_address_full_does_not_guess_ward(self):
        self.import_units()
        write(self.tmp / "data/offices/99-thu-nghiem.csv", [self.office(address="Số 8 ngõ 6 phố B")],
              self.c.OFFICE_FIELDS)
        self.assertEqual(self.run_script("build.py").returncode, 0)
        data = json.loads((self.tmp / "dist/offices.json").read_text(encoding="utf-8"))
        self.assertEqual(data[0]["address_full"], "Số 8 ngõ 6 phố B, Tỉnh Thử Nghiệm")

    def expect_error(self, rows, needle):
        self.import_units()
        write(self.tmp / "data/offices/99-thu-nghiem.csv", rows, self.c.OFFICE_FIELDS)
        r = self.run_script("validate.py")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn(needle, r.stdout)

    def test_rejects_old_district_level(self):
        self.expect_error([self.office(address="Số 1, phường A, quận B")], "địa chính 2 cấp")

    def test_accepts_huyen_lo_road_name(self):
        self.import_units()
        write(self.tmp / "data/offices/99-thu-nghiem.csv", [
            self.office(address="Huyện Lộ 98, khu phố 1, phường Mẫu Một"),
            self.office(office_id="99002-ubnd-1", unit_code="99002", unit_name="Mẫu Hai",
                        address="Đường huyện 16C, ấp 1, xã Mẫu Hai")], self.c.OFFICE_FIELDS)
        r = self.run_script("validate.py")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_rejects_district_after_road_name(self):
        self.expect_error([self.office(address="Huyện lộ 5, xã A, huyện B")], "địa chính 2 cấp")

    def test_rejects_former_commune_name(self):
        self.expect_error([self.office(address="Thôn 2, xã Lạ Xa")], "không nạp tên đơn vị cũ")

    def test_accepts_marked_former_name_and_street_names(self):
        self.import_units()
        write(self.tmp / "data/offices/99-thu-nghiem.csv", [
            self.office(address="Khu 8 (xã Lạ Xa cũ), phường Mẫu Một"),
            self.office(office_id="99002-ubnd-1", unit_code="99002", unit_name="Mẫu Hai",
                        address="Số 2 Xã Đàn, đường liên xã Mẫu Ba, xã Mẫu Hai")], self.c.OFFICE_FIELDS)
        r = self.run_script("validate.py")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_rejects_unknown_unit(self):
        self.expect_error([self.office(unit_code="99999", office_id="99999-ubnd-1")], "không có trong danh mục")

    def test_rejects_conflicting_values(self):
        self.expect_error([self.office(phone="0241234567"), self.office(phone="0247654321")], "cột phone")

    def test_stale_value_is_overridden_not_conflict(self):
        self.import_units()
        write(self.tmp / "data/offices/99-thu-nghiem.csv", [
            self.office(phone="0241234567", verification="stale_suspected"),
            self.office(phone="0247654321", checked_date="2026-02-01")], self.c.OFFICE_FIELDS)
        self.assertEqual(self.run_script("validate.py").returncode, 0)

    def test_rejects_tax_office_at_commune_level(self):
        self.expect_error([self.office(office_id="99001-thue-1", office_type="thue")], "không dùng cho cấp")

    def test_partial_village_counts(self):
        self.import_units()
        directory = self.tmp / "data/units"
        counts = [dict(unit_code=code, unit_full_name=name, province_code="99",
                       count_after="1", source_id="fake-src")
                  for code, name in [("99001", "Phường Mẫu Một"), ("99002", "Xã Mẫu Hai"),
                                     ("99003", "Đặc khu Mẫu Ba")]]
        names = [dict(unit_code=c["unit_code"], unit_full_name=c["unit_full_name"],
                      province_code="99", village_type="thon", village_name="A", source_id="fake-src")
                 for c in counts]
        def validate(n, target, rows):
            write(directory / "village-counts-provinces.csv", [
                dict(province_code="99", province_full_name="Tỉnh Thử Nghiệm", count_after=str(target),
                     status="done", as_of="2026-01-01", source_id="fake-src")], self.c.VILLAGE_PROVINCE_FIELDS)
            write(directory / "village-counts.csv", counts[:n], self.c.VILLAGE_COUNT_FIELDS)
            write(directory / "villages.csv", names[:rows], self.c.VILLAGE_FIELDS)
            return self.run_script("validate.py")
        for n in (1, 3):
            result = validate(n, 3, n)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("vượt tổng tỉnh", validate(2, 1, 2).stdout)
        self.assertIn("khác tổng tỉnh", validate(3, 4, 3).stdout)
        self.assertIn("có 0 dòng", validate(2, 3, 1).stdout)

    def test_village_names_checked_against_count(self):
        v = {"unit_code": "99001", "unit_full_name": "Phường Mẫu Một", "province_code": "99",
             "village_type": "to_dan_pho", "village_name": "1", "formed_from": "", "source_id": "fake-src"}
        write(self.tmp / "data/units/village-counts.csv", [{
            "unit_code": "99001", "unit_full_name": "Phường Mẫu Một", "province_code": "99", "count_before": "3",
            "count_after": "2", "source_id": "fake-src"}], self.c.VILLAGE_COUNT_FIELDS)
        write(self.tmp / "data/units/villages.csv", [v], self.c.VILLAGE_FIELDS)
        self.expect_error([self.office()], "village-counts.csv ghi 2")
        write(self.tmp / "data/units/villages.csv", [v, v | {"village_name": "2", "village_type": "xx"}],
              self.c.VILLAGE_FIELDS)
        self.expect_error([self.office()], "village_type")

    def test_rejects_bad_links_and_unknown_source(self):
        self.expect_error([self.office(facebook="https://example.com/x")], "facebook")
        self.expect_error([self.office(source_id="khong-co")], "chưa khai báo")


if __name__ == "__main__":
    unittest.main()


class SchemaInSync(unittest.TestCase):
    def test_office_type_enum_matches_common(self):
        """schema/office.schema.json viết tay: danh sách office_type phải theo OFFICE_TYPES."""
        import common
        s = json.loads((REPO / "schema" / "office.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(set(s["properties"]["office_type"]["enum"]), set(common.OFFICE_TYPES))
