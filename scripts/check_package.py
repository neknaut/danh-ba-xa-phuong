"""Kiểm tra datapackage.json, ranh giới trong boundaries/ và CITATION.cff. Thoát với mã 1 nếu có lỗi.

    python scripts/check_package.py

Chỉ dùng thư viện chuẩn của Python:
- datapackage.json: mọi `path` tồn tại; cột của CSV khớp `schema.fields`; khoá chính không trùng.
- boundaries/: GeoJSON đọc được, là FeatureCollection có ghi công OSM; mã tỉnh, xã có trong
  danh mục hiện hành; mỗi đơn vị trong index.csv có đúng một feature và ngược lại;
  diện tích dương.
- CITATION.cff: có các khoá bắt buộc; `version` khớp `date-released`.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROVINCES_CSV, ROOT, UNITS_CSV, read_csv, read_header  # noqa: E402

OSM_ATTRIBUTION = "© OpenStreetMap contributors"


def resource_paths(res):
    p = res.get("path")
    return p if isinstance(p, list) else [p]


def check_datapackage(root, errors):
    try:
        pkg = json.loads((root / "datapackage.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        errors.append(f"datapackage.json: không đọc được ({e})")
        return
    names = set()
    for res in pkg.get("resources", []):
        name = res.get("name", "?")
        if name in names:
            errors.append(f"datapackage.json: tài nguyên '{name}' khai báo hai lần")
        names.add(name)
        for rel in resource_paths(res):
            if not rel or not (root / rel).is_file():
                errors.append(f"datapackage.json [{name}]: không thấy tệp {rel}")
                continue
            schema = res.get("schema")
            if res.get("format") != "csv" or not schema:
                continue
            path = root / rel
            want = [f["name"] for f in schema.get("fields", [])]
            got = read_header(path)
            if got != want:
                errors.append(f"datapackage.json [{name}]: cột {rel} là {got}, schema ghi {want}")
                continue
            pk = schema.get("primaryKey")
            if pk:
                pk = [pk] if isinstance(pk, str) else pk
                seen = set()
                for i, row in enumerate(read_csv(path), start=2):
                    key = tuple(row.get(k, "") for k in pk)
                    if key in seen:
                        errors.append(f"{rel}:{i}: khoá chính {pk} trùng {key}")
                    seen.add(key)


def load_geojson(path, errors):
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        errors.append(f"{path.name}: không đọc được GeoJSON ({e})")
        return []
    if doc.get("type") != "FeatureCollection":
        errors.append(f"{path.name}: không phải FeatureCollection")
        return []
    if OSM_ATTRIBUTION not in doc.get("attribution", ""):
        errors.append(f"{path.name}: thiếu ghi công '{OSM_ATTRIBUTION}'")
    feats = doc.get("features", [])
    for f in feats:
        g = f.get("geometry") or {}
        if g.get("type") not in ("Polygon", "MultiPolygon") or not g.get("coordinates"):
            errors.append(f"{path.name}: feature {f.get('properties', {})} không có hình Polygon/MultiPolygon")
    return feats


def check_boundaries(root, errors, provinces_csv=PROVINCES_CSV, units_csv=UNITS_CSV):
    bdir = root / "boundaries"
    if not (bdir / "index.csv").is_file():
        return  # chưa tạo ranh giới
    prov_codes = {r["province_code"] for r in read_csv(provinces_csv)}
    units = {r["unit_code"]: r for r in read_csv(units_csv)}

    features = {}
    for f in load_geojson(bdir / "provinces.geojson", errors):
        code = f.get("properties", {}).get("province_code", "")
        if code not in prov_codes:
            errors.append(f"provinces.geojson: mã tỉnh {code!r} không có trong danh mục")
        features[("tinh", code)] = features.get(("tinh", code), 0) + 1
    for path in sorted((bdir / "communes").glob("*.geojson")):
        pc = path.name.split("-", 1)[0]
        for f in load_geojson(path, errors):
            p = f.get("properties", {})
            code = p.get("unit_code", "")
            if code not in units:
                errors.append(f"{path.name}: mã xã {code!r} không có trong danh mục")
            elif units[code]["province_code"] != pc or p.get("province_code") != pc:
                errors.append(f"{path.name}: xã {code} thuộc tỉnh {units[code]['province_code']}, không phải {pc}")
            features[("xa", code)] = features.get(("xa", code), 0) + 1

    index = {}
    missing = {"level", "code", "area_km2"} - set(read_header(bdir / "index.csv"))
    if missing:
        errors.append(f"boundaries/index.csv: thiếu cột {sorted(missing)}")
        return
    for i, row in enumerate(read_csv(bdir / "index.csv"), start=2):
        key = (row["level"], row["code"])
        index[key] = row
        try:
            if float(row["area_km2"]) <= 0:
                errors.append(f"boundaries/index.csv:{i}: diện tích không dương")
        except ValueError:
            errors.append(f"boundaries/index.csv:{i}: area_km2 không phải số")
    for key, n in features.items():
        if n > 1:
            errors.append(f"boundaries: {key[0]} {key[1]} có {n} feature")
        if key not in index:
            errors.append(f"boundaries: {key[0]} {key[1]} có hình nhưng thiếu dòng trong index.csv")
    for key in index:
        if key not in features:
            errors.append(f"boundaries/index.csv: {key[0]} {key[1]} không có hình tương ứng")


CFF_REQUIRED = ("cff-version", "message", "title", "authors", "license", "version", "date-released")


def check_citation(root, errors):
    path = root / "CITATION.cff"
    if not path.is_file():
        errors.append("Thiếu CITATION.cff")
        return
    text = path.read_text(encoding="utf-8")
    top = dict(re.findall(r'^([a-z-]+):\s*"?([^"\n]*)"?\s*$', text, flags=re.M))
    keys = set(re.findall(r"^([a-z-]+):", text, flags=re.M))
    for k in CFF_REQUIRED:
        if k not in keys:
            errors.append(f"CITATION.cff: thiếu khoá {k}")
    ver, date = top.get("version", ""), top.get("date-released", "")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        errors.append(f"CITATION.cff: date-released {date!r} không theo dạng YYYY-MM-DD")
    elif ver != date.replace("-", "."):
        errors.append(f"CITATION.cff: version {ver!r} phải khớp date-released {date!r} (dạng YYYY.MM.DD)")


def run(root=ROOT):
    errors = []
    check_datapackage(root, errors)
    check_boundaries(root, errors)
    check_citation(root, errors)
    return errors


def main():
    errors = run()
    for e in errors:
        print(e)
    print(f"Đã kiểm tra datapackage.json, boundaries/, CITATION.cff: {len(errors)} lỗi.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
