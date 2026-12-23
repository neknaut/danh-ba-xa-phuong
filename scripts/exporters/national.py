"""Generate portable national extracts from the validated CSVs. Run at repository root."""
import argparse
import csv
import hashlib
import json
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

TABLES = {
    "sources": "data/sources.csv",
    "provinces": "data/units/provinces.csv",
    "communes": "data/units/communes.csv",
    "villages": "data/units/villages.csv",
    "offices": "dist/offices.csv",
    "changes": "data/units/changes.csv",
    "province_map_2025": "data/address_mapping/provinces-2025-07-01.csv",
    "population_2025": "data/demographics/provinces-2025-07-01.csv",
    "village_audit": "data/villages/audit.csv",
}
KEYS = {"sources":"source_id", "provinces":"province_code", "communes":"unit_code",
        "offices":"office_id", "population_2025":"province_code", "village_audit":"province_code"}
DIALECTS = ("postgresql", "mysql", "sqlserver")


def read_tables():
    tables = {}
    for name, path in TABLES.items():
        with open(path, encoding="utf-8-sig", newline="") as src:
            tables[name] = list(csv.DictReader(src))
    kinds = {s["source_id"]: s["kind"] for s in tables["sources"]}
    for village in tables["villages"]:
        village["source_kind"] = kinds[village["source_id"]]
    return tables


def literal(value, dialect):
    prefix = "N" if dialect == "sqlserver" else ""
    return prefix + "'" + value.replace("'", "''") + "'"


def statements(tables, dialect):
    def ident(k):
        if not k.isidentifier() or not k.isascii():
            raise ValueError(k)
        return {"mysql": f"`{k}`", "sqlserver": f"[{k}]"}.get(dialect, f'"{k}"')

    if dialect == "mysql":
        yield "SET NAMES utf8mb4; SET SESSION sql_mode='STRICT_ALL_TABLES,NO_BACKSLASH_ESCAPES';"
    elif dialect == "sqlserver":
        yield "SET XACT_ABORT ON; BEGIN TRANSACTION;"
    else:
        yield "BEGIN;"
        if dialect == "postgresql":
            yield "SET LOCAL standard_conforming_strings = on;"
    for name, rows in tables.items():
        fields = list(rows[0])
        columns = []
        indexes = []
        for field in fields:
            indexed = field in ("unit_code", "province_code", "postal_code", KEYS.get(name))
            typ = ("NVARCHAR(160)" if indexed else "NVARCHAR(MAX)") if dialect == "sqlserver" else (
                "VARCHAR(160)" if indexed else "TEXT")
            pk = field == KEYS.get(name)
            columns.append(ident(field) + " " + typ + (" NOT NULL PRIMARY KEY" if pk else ""))
            if indexed and not pk:
                indexes.append(field)
        if "province_code" in fields and name != "provinces":
            columns.append("FOREIGN KEY (province_code) REFERENCES vad_provinces(province_code)")
        if name == "villages":
            columns.append("FOREIGN KEY (unit_code) REFERENCES vad_communes(unit_code)")
        suffix = " ENGINE=InnoDB DEFAULT CHARSET=utf8mb4" if dialect == "mysql" else ""
        yield f"CREATE TABLE vad_{name} (" + ", ".join(columns) + ")" + suffix + ";"
        for start in range(0, len(rows), 200):
            batch = rows[start:start+200]
            values = ["(" + ",".join(literal(r[k], dialect) for k in fields) + ")" for r in batch]
            yield f"INSERT INTO vad_{name} VALUES\n" + ",\n".join(values) + ";"
        for col in indexes:
            yield f"CREATE INDEX ix_{name}_{col} ON vad_{name} ({col});"
    if dialect != "mysql":
        yield "COMMIT;"


def postgis(path):
    files = [Path("boundaries/provinces.geojson"), *sorted(Path("boundaries/communes").glob("*.geojson"))]
    count = 0
    with path.open("w", encoding="utf-8") as out:
        print("-- © OpenStreetMap contributors, ODbL 1.0. Requires PostGIS.\nBEGIN;", file=out)
        print("SET LOCAL standard_conforming_strings = on;", file=out)
        print("CREATE TABLE vad_boundaries (code TEXT PRIMARY KEY, properties JSONB, geom geometry(MultiPolygon,4326));", file=out)
        for file in files:
            for f in json.loads(file.read_text(encoding="utf-8"))["features"]:
                props = f["properties"]
                code = props.get("unit_code") or props["province_code"]
                attrs, geom = [literal(json.dumps(v, ensure_ascii=False, separators=(",", ":")), "postgresql")
                               for v in (props, f["geometry"])]
                print(f"INSERT INTO vad_boundaries VALUES ({literal(code,'postgresql')},{attrs},"
                      f"ST_Multi(ST_SetSRID(ST_GeomFromGeoJSON({geom}),4326)));", file=out)
                count += 1
        print("CREATE INDEX vad_geometry ON vad_boundaries USING GIST(geom);\nCOMMIT;", file=out)
    return count


def archive(out, fmt, paths, counts):
    name = f"vietadmindata-{fmt}.zip"
    tmp = out / (name + ".tmp")
    license_file = "boundaries/LICENSE" if fmt == "postgis" else "LICENSE-DATA.md"
    with ZipFile(tmp, "w", ZIP_DEFLATED) as z:
        for path in paths:
            z.write(path, path.name)
        z.write(license_file)
        z.write("docs/downloads.md")
        z.writestr("counts.json", json.dumps(counts, indent=2))
    with ZipFile(tmp) as z:
        if z.testzip():
            raise ValueError(name)
    tmp.replace(out / name)
    return name


def generate(out, tmp):
    import pyarrow as pa
    import pyarrow.parquet as pq
    import xlsxwriter

    out.mkdir(parents=True, exist_ok=True)
    tables = read_tables()
    counts = {name: len(rows) for name, rows in tables.items()}
    packages = {}

    def save(fmt, paths, sizes=counts):
        packages[fmt] = archive(out, fmt, paths, sizes)

    for dialect in DIALECTS:
        file = tmp / (dialect + ".sql")
        file.write_text("\n".join(statements(tables, dialect))+"\n", encoding="utf-8")
        save(dialect, [file])
    db = tmp / "vietadmindata.sqlite"
    con = sqlite3.connect(db)
    try:
        con.execute("PRAGMA foreign_keys=ON")
        con.executescript("\n".join(statements(tables, "sqlite")))
        if con.execute("PRAGMA integrity_check").fetchone()[0] != "ok" or con.execute("PRAGMA foreign_key_check").fetchone():
            raise ValueError("SQLite integrity")
        for name, size in counts.items():
            if con.execute(f"SELECT count(*) FROM vad_{name}").fetchone()[0] != size:
                raise ValueError(name)
    finally:
        con.close()
    save("sqlite", [db])
    xlsx = tmp / "vietadmindata.xlsx"
    with xlsxwriter.Workbook(str(xlsx), {"constant_memory":True}) as book:
        header = book.add_format({"bold":True, "bg_color":"#122555", "font_color":"white"})
        for name, rows in tables.items():
            fields = list(rows[0])
            sheet = book.add_worksheet(name)
            sheet.freeze_panes(1, 1)
            sheet.autofilter(0, 0, len(rows), len(fields)-1)
            for j, k in enumerate(fields):
                sheet.set_column(j, j, 35 if "name" in k or k == "address" else 20)
                sheet.write_string(0, j, k, header)
            for i, row in enumerate(rows, 1):
                for j, k in enumerate(fields):
                    if sheet.write_string(i, j, row[k]) != 0:
                        raise ValueError((name, i, k))
            with (tmp / (name + ".jsonl")).open("w", encoding="utf-8") as file:
                for row in rows:
                    print(json.dumps(row, ensure_ascii=False), file=file)
            parquet = tmp / (name + ".parquet")
            pq.write_table(pa.Table.from_pylist(rows), parquet, compression="zstd")
            if pq.read_metadata(parquet).num_rows != len(rows):
                raise ValueError(name)
    save("excel", [xlsx])
    save("mongodb", sorted(tmp.glob("*.jsonl")))
    save("parquet", sorted(tmp.glob("*.parquet")))
    geo = tmp / "postgis.sql"
    save("postgis", [geo], {"boundaries":postgis(geo)})
    manifest = {fmt: {"file": name, "bytes": (out/name).stat().st_size,
                      "sha256": hashlib.sha256((out/name).read_bytes()).hexdigest()}
                for fmt, name in packages.items()}
    (out / "downloads.json").write_text(json.dumps(manifest, indent=2)+"\n", encoding="utf-8")
    print(counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("exports"))
    with TemporaryDirectory() as tmp:
        generate(parser.parse_args().out, Path(tmp))
