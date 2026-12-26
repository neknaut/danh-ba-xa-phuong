import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from importers.chan_trang import merge_rows  # noqa: E402


def row(oid, addr, **kw):
    return {"office_id": oid, "source_id": "trang-xa-91-2026", "address": addr} | kw


class MergeRowsTest(unittest.TestCase):
    def test_keeps_rows_missing_from_raw(self):
        # Dòng chép tay thẳng vào data/offices, không có trong bản chép: không được xóa.
        old = [row("1-ubnd-1", "Ấp 1, xã A"), row("2-ubnd-1", "Số 9 đường B, phường B")]
        out, diffs = merge_rows(old, [row("1-ubnd-1", "Ấp 1, xã A")])
        self.assertEqual(out, old)
        self.assertEqual(diffs, [])

    def test_does_not_overwrite_edited_row(self):
        old = [row("1-ubnd-1", "Ấp 1, xã A", notes="sửa tay", checked_date="2026-12-25")]
        out, diffs = merge_rows(old, [row("1-ubnd-1", "ấp 1 xã A", checked_date="2026-12-23")])
        self.assertEqual(out, old)
        self.assertEqual(diffs, [])

    def test_reports_different_address(self):
        old = [row("1-ubnd-1", "Ấp 1, xã A")]
        out, diffs = merge_rows(old, [row("1-ubnd-1", "Ấp 2, xã A")])
        self.assertEqual(out, old)
        self.assertEqual(len(diffs), 1)

    def test_adds_new_row(self):
        new = row("3-ubnd-1", "Thôn C, xã C")
        out, _ = merge_rows([row("1-ubnd-1", "Ấp 1, xã A")], [new])
        self.assertIn(new, out)
        self.assertEqual(len(out), 2)


if __name__ == "__main__":
    unittest.main()
