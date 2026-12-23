import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from common import DATA, read_csv, load_ref
from province_history import snapshot
from audit_villages import audit


class HistoryTest(unittest.TestCase):
    def setUp(self):
        self.prov, _, self.sources = load_ref()

    def test_snapshot(self):
        data = snapshot(DATA, self.prov, self.sources)
        dest = {r["old_province_name"]: r["province_code"] for r in data["province_mapping"]}
        self.assertEqual(dest["Hà Giang"], "08")
        self.assertEqual(dest["Hà Nội"], "01")
        stats = {r["province_code"]: r for r in data["statistics"]}
        self.assertNotIn("01", stats)
        self.assertEqual(stats["79"]["population"], 14002598)

    def test_duplicate(self):
        def duplicate(path):
            rows = read_csv(path)
            rows[-1] = rows[0]
            return rows
        with patch("province_history.read_csv", duplicate):
            with self.assertRaises(ValueError):
                snapshot(DATA, self.prov, self.sources)

    def test_audit(self):
        expected = [{k: str(v) for k, v in row.items()} for row in audit()]
        self.assertEqual(read_csv(DATA / "villages/audit.csv"), expected,
                         "Chạy python scripts/audit_villages.py")
