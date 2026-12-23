"""Verify the downloadable archives without requiring external database servers."""
import csv
import hashlib
import json
import sqlite3
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
from zipfile import ZipFile

import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from exporters.national import TABLES


def verify(folder):
    manifest = json.loads((folder / "downloads.json").read_text())
    assert set(manifest) == {"excel","mysql","sqlserver","postgresql","mongodb","parquet","sqlite","postgis"}
    sizes = {}
    for name, src in TABLES.items():
        with open(src, encoding="utf-8", newline="") as f:
            sizes[name] = sum(1 for _ in csv.DictReader(f))
    for fmt, info in manifest.items():
        path = folder / info["file"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == info["sha256"]
        with ZipFile(path) as archive, TemporaryDirectory() as tmp:
            assert not archive.testzip()
            if fmt == "postgis":
                assert "boundaries/LICENSE" in archive.namelist()
                assert archive.read("postgis.sql").count(b"INSERT INTO vad_boundaries") == json.loads(archive.read("counts.json"))["boundaries"]
                continue
            assert "LICENSE-DATA.md" in archive.namelist()
            assert json.loads(archive.read("counts.json")) == sizes
            if fmt == "excel":
                with ZipFile(archive.extract("vietadmindata.xlsx", tmp)) as book:
                    for i, size in enumerate(sizes.values(), 1):
                        with book.open(f"xl/worksheets/sheet{i}.xml") as stream:
                            total = 0
                            for _, el in ElementTree.iterparse(stream):
                                if el.tag.endswith("}row"):
                                    total += 1
                                el.clear()
                            assert total == size + 1
            elif fmt == "sqlite":
                db = sqlite3.connect(archive.extract("vietadmindata.sqlite", tmp))
                assert db.execute("SELECT unit_full_name FROM vad_communes WHERE unit_code='00004'").fetchone() == ("Phường Ba Đình",)
                db.close()
            elif fmt == "parquet":
                for name, size in sizes.items():
                    assert pq.read_metadata(archive.extract(name+".parquet", tmp)).num_rows == size
            elif fmt == "mongodb":
                for name, size in sizes.items():
                    with archive.open(name+".jsonl") as stream:
                        assert sum(1 for line in stream if json.loads(line)) == size
            else:
                sql = archive.read(fmt + ".sql").decode()
                for name in sizes:
                    assert f"CREATE TABLE vad_{name} " in sql
    print("Verified", len(manifest), "archives")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
