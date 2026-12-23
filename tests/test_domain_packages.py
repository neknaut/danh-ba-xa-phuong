import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from export_domain import catalog, domain_package, export


class DomainPackages(unittest.TestCase):
    def test_catalog(self):
        _, groups = catalog(ROOT)
        for domain in groups:
            with self.subTest(domain=domain):
                package, paths = domain_package(ROOT, domain)
                self.assertEqual(len(paths), len(set(paths)))
                if domain == "geography":
                    self.assertTrue(all(p.startswith("boundaries/") for p in paths))
                    self.assertEqual(package["licenses"][0]["name"], "ODbL-1.0")
                else:
                    self.assertIn("data/sources.csv", paths)
                    self.assertIn("LICENSE-DATA.md", paths)

    def test_postal_archive(self):
        with TemporaryDirectory() as tmp:
            with ZipFile(export(ROOT, "postal", Path(tmp))) as archive:
                meta = json.loads(archive.read("datapackage.json"))
                for resource in meta["resources"]:
                    path = resource["path"]
                    self.assertEqual(archive.read(path), (ROOT / path).read_bytes())
                self.assertIn("data/units/postal-codes.csv", archive.namelist())

    def test_geography_archive(self):
        with TemporaryDirectory() as tmp:
            with ZipFile(export(ROOT, "geography", Path(tmp))) as archive:
                self.assertIsNone(archive.testzip())
                self.assertIn("boundaries/LICENSE", archive.namelist())
                self.assertNotIn("data/sources.csv", archive.namelist())
