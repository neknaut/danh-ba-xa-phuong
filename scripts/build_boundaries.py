"""Tách ranh giới tỉnh, xã từ file OpenStreetMap và ghép với mã chính thức.

Chạy trên máy của bạn với file Việt Nam tải từ Geofabrik:

    python -m pip install "osmium>=4,<5" "shapely>=2,<3" "pyproj>=3.6,<4"
    python scripts/build_boundaries.py vietnam-latest.osm.pbf

Kết quả ghi vào boundaries/ (giấy phép ODbL, tách riêng khỏi data/ và dist/):

    boundaries/provinces.geojson              34 tỉnh, thành phố
    boundaries/communes/<mã tỉnh>-<tên>.geojson  xã, phường, đặc khu của từng tỉnh
    boundaries/index.csv                      mỗi đơn vị một dòng: quan hệ OSM, diện tích, khung bao
    boundaries/match-report.md                đơn vị OSM thiếu, khớp không chắc, quan hệ OSM thừa
    boundaries/metadata.json                  ngày dữ liệu OSM, tham số

Khác các script còn lại, script này cần 3 thư viện ngoài (osmium, shapely, pyproj).
Diện tích và khung bao tính từ hình gốc của OSM (trước khi làm gọn), theo ellipsoid WGS84.
Đó là số tính toán, không phải số liệu chính thức.
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROVINCES_CSV, ROOT, UNITS_CSV, read_csv  # noqa: E402
from vn_text import nfc, norm_name  # noqa: E402

PROVINCE_LEVEL = "4"
COMMUNE_LEVELS = {"6", "7", "8", "9"}
UNIT_TYPES = {"xã": "Xã", "phường": "Phường", "đặc khu": "Đặc khu"}
AREA_NOTE = "Tính từ hình OpenStreetMap, không phải số liệu chính thức"
INDEX_FIELDS = ["level", "code", "name", "province_code", "osm_relation_id", "osm_name",
                "osm_admin_level", "area_km2", "min_lon", "min_lat", "max_lon", "max_lat", "match"]


# ---------------------------------------------------------------- so khớp tên (không cần osmium)

def province_key(name):
    s = nfc(name).strip().lower()
    s = re.sub(r"\s+", " ", s)
    for p in ("thành phố ", "tỉnh ", "tp. ", "tp "):
        if s.startswith(p):
            s = s[len(p):]
            break
    return norm_name(s)


def unit_type_of(name):
    s = nfc(name).strip().lower()
    for p, t in UNIT_TYPES.items():
        if s.startswith(p + " "):
            return t
    return ""


def is_obsolete(tags, today=None):
    end = (tags.get("end_date") or "").strip()
    if not end:
        return False
    today = today or date.today().isoformat()
    return end[:10] <= today


def code_tags(tags):
    """Giá trị các thẻ có thể chứa mã thống kê (ref, ref:gso, gso:code...)."""
    out = set()
    for k, v in tags.items():
        if k == "ref" or "gso" in k.lower():
            for part in re.split(r"[;,\s]+", v or ""):
                if part.isdigit():
                    out.add(part.zfill(5))
    return out


def match_provinces(provinces, candidates):
    """provinces: [{province_code, province_name, province_full_name}]
    candidates: [{id, name, tags}] (admin_level 4).
    Trả về ({province_code: candidate}, [ghi chú])."""
    by_key = defaultdict(list)
    for c in candidates:
        by_key[province_key(c["name"])].append(c)
    result, notes = {}, []
    for p in provinces:
        cands = by_key.get(province_key(p["province_name"]), [])
        if len(cands) == 1:
            result[p["province_code"]] = cands[0]
        elif len(cands) > 1:
            notes.append(f"Tỉnh {p['province_name']}: {len(cands)} quan hệ OSM cùng tên, bỏ qua")
    return result, notes


def match_communes(units, candidates):
    """units: [{unit_code, unit_name, unit_type, province_code}]
    candidates: [{id, name, admin_level, province_code, tags}], province_code gán theo vị trí.
    Trả về ({unit_code: (candidate, cách khớp)}, [ghi chú], [candidate không dùng])."""
    by_code = defaultdict(list)
    by_name = defaultdict(list)
    for c in candidates:
        for code in code_tags(c["tags"]):
            by_code[code].append(c)
        if c.get("province_code"):
            by_name[(c["province_code"], norm_name(c["name"]))].append(c)

    # Mức admin_level mà phần lớn xã khớp duy nhất, để chọn khi có nhiều ứng viên.
    level_votes = Counter()
    for u in units:
        cands = by_name.get((u["province_code"], norm_name(u["unit_name"])), [])
        if len(cands) == 1:
            level_votes[cands[0]["admin_level"]] += 1
    main_level = level_votes.most_common(1)[0][0] if level_votes else None

    result, notes, used = {}, [], set()
    for u in units:
        code = u["unit_code"]
        coded = [c for c in by_code.get(code, []) if norm_name(c["name"]) == norm_name(u["unit_name"])]
        if len(coded) == 1:
            result[code] = (coded[0], "mã")
            used.add(coded[0]["id"])
            continue
        cands = by_name.get((u["province_code"], norm_name(u["unit_name"])), [])
        if len(cands) > 1:
            typed = [c for c in cands if unit_type_of(c["name"]) == u["unit_type"]]
            if len(typed) == 1:
                cands = typed
            elif main_level:
                lv = [c for c in (typed or cands) if c["admin_level"] == main_level]
                if len(lv) == 1:
                    cands = lv
        if len(cands) == 1:
            result[code] = (cands[0], "tên")
            used.add(cands[0]["id"])
        elif len(cands) > 1:
            ids = ", ".join(f"r{c['id']}" for c in cands)
            notes.append(f"{u['unit_type']} {u['unit_name']} ({code}): nhiều quan hệ OSM cùng tên ({ids}), bỏ qua")
    unused = [c for c in candidates if c["id"] not in used
              and (main_level is None or c["admin_level"] == main_level)]
    return result, notes, unused


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")
    return s or "tinh"


# ---------------------------------------------------------------- đọc OSM (cần osmium)

def read_osm(path):
    import osmium
    from shapely import from_wkb

    wkb = osmium.geom.WKBFactory()
    provinces, communes = [], []
    fp = (osmium.FileProcessor(str(path))
          .with_areas(osmium.filter.TagFilter(("boundary", "administrative")))
          .with_filter(osmium.filter.EntityFilter(osmium.osm.AREA)))
    for area in fp:
        if area.from_way():
            continue
        tags = {t.k: t.v for t in area.tags}
        level = tags.get("admin_level", "")
        name = tags.get("name:vi") or tags.get("name") or ""
        if not name or is_obsolete(tags):
            continue
        if level != PROVINCE_LEVEL and level not in COMMUNE_LEVELS:
            continue
        if level in COMMUNE_LEVELS and not unit_type_of(name):
            continue
        try:
            geom = from_wkb(bytes.fromhex(wkb.create_multipolygon(area)))
        except Exception as e:  # vòng không khép kín, thiếu thành viên...
            print(f"  bỏ qua r{area.orig_id()} {name}: {e}", file=sys.stderr)
            continue
        item = {"id": area.orig_id(), "name": nfc(name), "admin_level": level, "tags": tags, "geom": geom}
        (provinces if level == PROVINCE_LEVEL else communes).append(item)

    header = osmium.io.Reader(str(path), osmium.osm.osm_entity_bits.NOTHING)
    stamp = header.header().get("osmosis_replication_timestamp", "")
    header.close()
    return provinces, communes, stamp


def assign_province(communes, province_geoms):
    from shapely import STRtree
    codes = list(province_geoms)
    tree = STRtree([province_geoms[c] for c in codes])
    for c in communes:
        pt = c["geom"].representative_point()
        hits = [codes[i] for i in tree.query(pt, predicate="within")]
        c["province_code"] = hits[0] if len(hits) == 1 else ""


def assign_orphans(communes, units, missing_codes):
    """Xã nằm ngoài mọi tỉnh đã có hình (quan hệ tỉnh trên OSM hỏng): gán tỉnh theo tên,
    chỉ khi tên khớp đúng một tỉnh trong các tỉnh còn thiếu hình."""
    names = defaultdict(set)
    for u in units:
        if u["province_code"] in missing_codes:
            names[norm_name(u["unit_name"])].add(u["province_code"])
    for c in communes:
        if not c["province_code"]:
            pcs = names.get(norm_name(c["name"]), set())
            if len(pcs) == 1:
                c["province_code"] = next(iter(pcs))


def feature(geom, props, tolerance, grid):
    from shapely import set_precision
    from shapely.geometry import mapping
    g = geom.simplify(tolerance, preserve_topology=True) if tolerance > 0 else geom
    g = set_precision(g, grid) if grid > 0 else g
    if g.is_empty:
        g = geom
    return {"type": "Feature", "properties": props, "geometry": mapping(g)}


def measure(geom, geod):
    area, _ = geod.geometry_area_perimeter(geom)
    minx, miny, maxx, maxy = geom.bounds
    return round(abs(area) / 1e6, 3), [round(minx, 5), round(miny, 5), round(maxx, 5), round(maxy, 5)]


def write_geojson(path, features, stamp):
    path.parent.mkdir(parents=True, exist_ok=True)
    doc = {"type": "FeatureCollection",
           "attribution": "© OpenStreetMap contributors, ODbL 1.0",
           "osm_data_timestamp": stamp,
           "features": features}
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pbf", type=Path, help="file .osm.pbf của Việt Nam (Geofabrik)")
    ap.add_argument("--out", type=Path, default=ROOT / "boundaries", help="thư mục kết quả")
    ap.add_argument("--tolerance", type=float, default=0.0002,
                    help="độ làm gọn hình, đơn vị độ (0.0002 ≈ 22 m; 0 = giữ nguyên)")
    ap.add_argument("--grid", type=float, default=0.00001, help="làm tròn toạ độ (0.00001 ≈ 1 m)")
    a = ap.parse_args(argv)

    try:
        from pyproj import Geod
    except ImportError:
        sys.exit('Thiếu thư viện. Chạy: python -m pip install "osmium>=4,<5" "shapely>=2,<3" "pyproj>=3.6,<4"')
    if not a.pbf.exists():
        sys.exit(f"Không thấy file {a.pbf}")

    provinces = read_csv(PROVINCES_CSV)
    units = read_csv(UNITS_CSV)
    print(f"Đọc {a.pbf} (vài phút với file cả nước)...")
    osm_prov, osm_comm, stamp = read_osm(a.pbf)
    print(f"  {len(osm_prov)} quan hệ cấp tỉnh, {len(osm_comm)} quan hệ có tên xã/phường/đặc khu")

    pmatch, pnotes = match_provinces(provinces, osm_prov)
    assign_province(osm_comm, {pc: c["geom"] for pc, c in pmatch.items()})
    missing_codes = {p["province_code"] for p in provinces} - set(pmatch)
    assign_orphans(osm_comm, units, missing_codes)
    cmatch, cnotes, unused = match_communes(units, osm_comm)

    geod = Geod(ellps="WGS84")
    out = a.out
    index = []

    feats = []
    for p in provinces:
        c = pmatch.get(p["province_code"])
        if c:
            geom, how = c["geom"], "tên"
            rid, oname, olevel = c["id"], c["name"], c["admin_level"]
        else:
            # Quan hệ tỉnh trên OSM hỏng: ghép hình các xã đã khớp của tỉnh.
            from shapely.ops import unary_union
            parts = [m[0]["geom"] for code, m in cmatch.items()
                     if any(u["unit_code"] == code and u["province_code"] == p["province_code"] for u in units)]
            if not parts:
                continue
            geom, how = unary_union(parts).buffer(0), "ghép xã"
            rid, oname, olevel = "", "", ""
            pnotes.append(f"Tỉnh {p['province_name']}: quan hệ OSM không dựng được hình, "
                          f"dùng hình ghép {len(parts)} xã đã khớp")
        area, bbox = measure(geom, geod)
        props = {"province_code": p["province_code"], "province_name": p["province_name"],
                 "province_full_name": p["province_full_name"], "osm_relation_id": rid,
                 "osm_name": oname, "area_km2": area, "bbox": bbox, "area_note": AREA_NOTE,
                 "geometry_method": "quan hệ OSM" if c else "ghép hình các xã"}
        feats.append(feature(geom, props, a.tolerance, a.grid))
        index.append(dict(zip(INDEX_FIELDS, ["tinh", p["province_code"], p["province_full_name"],
                                             p["province_code"], rid, oname, olevel,
                                             area, *bbox, how])))
    write_geojson(out / "provinces.geojson", feats, stamp)

    by_prov = defaultdict(list)
    for u in units:
        by_prov[u["province_code"]].append(u)
    sizes = {}
    for p in provinces:
        feats = []
        for u in by_prov[p["province_code"]]:
            m = cmatch.get(u["unit_code"])
            if not m:
                continue
            c, how = m
            area, bbox = measure(c["geom"], geod)
            props = {"unit_code": u["unit_code"], "unit_name": u["unit_name"],
                     "unit_full_name": u["unit_full_name"], "unit_type": u["unit_type"],
                     "province_code": u["province_code"], "osm_relation_id": c["id"],
                     "osm_name": c["name"], "osm_admin_level": c["admin_level"],
                     "area_km2": area, "bbox": bbox, "area_note": AREA_NOTE}
            feats.append(feature(c["geom"], props, a.tolerance, a.grid))
            index.append(dict(zip(INDEX_FIELDS, ["xa", u["unit_code"], u["unit_full_name"],
                                                 u["province_code"], c["id"], c["name"], c["admin_level"],
                                                 area, *bbox, how])))
        path = out / "communes" / f"{p['province_code']}-{slug(p.get('name_en'))}.geojson"
        write_geojson(path, feats, stamp)
        sizes[path.name] = path.stat().st_size

    with open(out / "index.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=INDEX_FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(index)

    # Báo cáo
    pname = {p["province_code"]: p["province_name"] for p in provinces}
    lines = ["# Báo cáo ghép ranh giới OpenStreetMap", "",
             f"Dữ liệu OSM: {stamp or 'không rõ ngày'}. "
             f"Tỉnh: {len(pmatch)}/{len(provinces)}. Xã, phường, đặc khu: {len(cmatch)}/{len(units)}.", ""]
    lines += ["| Tỉnh | Khớp | Tổng |", "|---|---|---|"]
    for p in provinces:
        n = sum(1 for u in by_prov[p["province_code"]] if u["unit_code"] in cmatch)
        lines.append(f"| {p['province_name']} | {n} | {len(by_prov[p['province_code']])} |")
    missing_p = [p for p in provinces if p["province_code"] not in pmatch]
    lines += ["", "## Tỉnh OSM chưa có hoặc chưa khớp", ""]
    lines += [f"- {p['province_full_name']} ({p['province_code']})" for p in missing_p] or ["- Không có"]
    lines += ["", "## Xã, phường, đặc khu OSM chưa có hoặc chưa khớp", ""]
    missing_u = [u for u in units if u["unit_code"] not in cmatch]
    lines += [f"- {pname.get(u['province_code'], u['province_code'])}: {u['unit_full_name']} ({u['unit_code']})"
              for u in missing_u] or ["- Không có"]
    lines += ["", "## Khớp không chắc, đã bỏ qua", ""]
    lines += [f"- {n}" for n in pnotes + cnotes] or ["- Không có"]
    lines += ["", "## Quan hệ OSM cùng cấp nhưng không khớp đơn vị nào (có thể là tên cũ hoặc viết khác)", ""]
    lines += [f"- {pname.get(c.get('province_code'), 'ngoài 34 tỉnh đã khớp')}: {c['name']} (r{c['id']})"
              for c in sorted(unused, key=lambda c: (c.get("province_code") or "99", c["name"]))] or ["- Không có"]
    (out / "match-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    meta = {"osm_data_timestamp": stamp, "source_file": a.pbf.name,
            "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "simplify_tolerance_deg": a.tolerance, "coordinate_grid_deg": a.grid,
            "area_method": "pyproj Geod WGS84, hình gốc trước khi làm gọn",
            "attribution": "© OpenStreetMap contributors", "license": "ODbL-1.0",
            "provinces_matched": len(pmatch), "communes_matched": len(cmatch)}
    (out / "metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Tỉnh khớp {len(pmatch)}/{len(provinces)}; xã khớp {len(cmatch)}/{len(units)} "
          f"({100 * len(cmatch) / max(len(units), 1):.1f}%)")
    big = max(sizes.values()) if sizes else 0
    print(f"File tỉnh lớn nhất: {big / 1e6:.1f} MB. Chi tiết: {out / 'match-report.md'}")


if __name__ == "__main__":
    main()
