"""Kiểm thử phần so khớp của scripts/build_boundaries.py bằng dữ liệu giả (không cần osmium)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_boundaries as bb  # noqa: E402


def cand(i, name, level="8", pc="99", **tags):
    return {"id": i, "name": name, "admin_level": level, "province_code": pc, "tags": tags}


UNITS = [
    {"unit_code": "99001", "unit_name": "Mẫu Một", "unit_type": "Phường", "province_code": "99"},
    {"unit_code": "99002", "unit_name": "Mẫu Hai", "unit_type": "Xã", "province_code": "99"},
    {"unit_code": "99003", "unit_name": "Mẫu Ba", "unit_type": "Đặc khu", "province_code": "99"},
    {"unit_code": "99004", "unit_name": "Hoà Bình", "unit_type": "Xã", "province_code": "99"},
]


class Boundaries(unittest.TestCase):
    def test_province_key(self):
        self.assertEqual(bb.province_key("Thành phố Hà Nội"), bb.province_key("Hà Nội"))
        self.assertEqual(bb.province_key("Tỉnh Khánh Hoà"), bb.province_key("Khánh Hòa"))

    def test_match_provinces(self):
        prov = [{"province_code": "99", "province_name": "Thử Nghiệm", "province_full_name": "Tỉnh Thử Nghiệm"}]
        m, notes = bb.match_provinces(prov, [{"id": 7, "name": "Tỉnh Thử Nghiệm", "tags": {}}])
        self.assertEqual(m["99"]["id"], 7)
        self.assertEqual(notes, [])

    def test_match_communes(self):
        cands = [
            cand(1, "Phường Mẫu Một"),
            cand(2, "Xã Mẫu Hai"), cand(3, "Phường Mẫu Hai"),          # khác loại: chọn Xã
            cand(4, "Xã Hòa Bình", **{"ref:gso": "99004"}),             # khớp theo mã, dấu kiểu mới
            cand(5, "Xã Tên Cũ"),                                       # không khớp
            cand(6, "Đặc khu Mẫu Ba", pc=""),                           # không rõ tỉnh, không khớp
        ]
        m, notes, unused = bb.match_communes(UNITS, cands)
        self.assertEqual(m["99001"][0]["id"], 1)
        self.assertEqual(m["99002"][0]["id"], 2)
        self.assertEqual(m["99004"], (cands[3], "mã"))
        self.assertNotIn("99003", m)
        self.assertIn(5, [c["id"] for c in unused])

    def test_ambiguous_is_skipped(self):
        cands = [cand(1, "Phường Mẫu Một", level="8"), cand(2, "Phường Mẫu Một", level="8")]
        m, notes, _ = bb.match_communes(UNITS[:1], cands)
        self.assertNotIn("99001", m)
        self.assertEqual(len(notes), 1)

    def test_obsolete_and_codes(self):
        self.assertTrue(bb.is_obsolete({"end_date": "2025-07-01"}, today="2026-12-23"))
        self.assertFalse(bb.is_obsolete({}, today="2026-12-23"))
        self.assertEqual(bb.code_tags({"ref:gso": "8", "name": "x"}), {"00008"})
        self.assertEqual(bb.unit_type_of("Đặc khu Côn Đảo"), "Đặc khu")


if __name__ == "__main__":
    unittest.main()
