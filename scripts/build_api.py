"""Dựng API JSON tĩnh (đọc được qua GitHub Pages) từ danh mục và dist/offices.json.

    python scripts/build.py              # tạo dist/offices.json trước
    python scripts/build_api.py [thư mục ra]   # mặc định: dist/api

Các tệp (đường dẫn tính từ thư mục ra):
- v1/index.json                  thông tin chung, danh sách loại cơ quan, các đường dẫn
- v1/provinces.json              34 tỉnh, thành phố (cho dropdown cấp tỉnh)
- v1/provinces/{mã tỉnh}.json    một tỉnh: cơ quan cấp tỉnh + danh sách xã (cho dropdown cấp xã)
- v1/communes.json               toàn bộ xã, phường, đặc khu (gọn, để tìm kiếm)
- v1/communes/{mã xã}.json       một xã: thông tin xã, tỉnh, cơ quan cấp xã
- v1/offices/{loại}.json         mọi cơ quan một loại (ubnd, cong_an, ...)

Mỗi cơ quan ghi kèm `sources`: nguồn, ngày đối chiếu, mức xác minh.
"""
import json
import shutil
import sys
from collections import defaultdict
from pathlib import Path

from common import ROOT, DIST, OFFICE_TYPES, VALUE_FIELDS, load_ref

VERSION = "v1"


def province_brief(p):
    return {"code": p["province_code"], "name": p["province_name"], "full_name": p["province_full_name"],
            "type": p["province_type"], "name_en": p["name_en"], "full_name_en": p["full_name_en"]}


def commune_brief(u):
    out = {"code": u["unit_code"], "name": u["unit_name"], "full_name": u["unit_full_name"], "type": u["unit_type"],
           "province_code": u["province_code"], "name_en": u["name_en"], "full_name_en": u["full_name_en"],
           "postal_code": u.get("postal_code", "")}
    if u.get("is_island") == "true":
        out["is_island"] = True
    return out


def office_record(o, srcs):
    out = {"id": o["office_id"], "level": o["level"], "type": o["office_type"],
           "type_name": OFFICE_TYPES[o["office_type"]][0], "province_code": o["province_code"],
           "commune_code": o.get("unit_code", "")}
    for k in VALUE_FIELDS:
        if o.get(k):
            out[k] = o[k]
    out["address_full"] = o.get("address_full", "")
    if o.get("notes"):
        out["notes"] = o["notes"]
    seen, sources = set(), []
    for field, pv in o["provenance"].items():
        sid = pv["source_id"]
        if sid in seen:
            continue
        seen.add(sid)
        s = srcs.get(sid, {})
        sources.append({"id": sid, "title": s.get("title", ""), "issuer": s.get("issuer", ""),
                        "doc_number": s.get("doc_number", ""), "url": s.get("url", ""),
                        "checked_date": pv["checked_date"], "verification": pv["verification"]})
    out["sources"] = sources
    return out


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def build(out_dir):
    prov, units, srcs = load_ref()
    offices = json.loads((DIST / "offices.json").read_text(encoding="utf-8"))
    root = out_dir / VERSION
    if root.exists():
        shutil.rmtree(root)
    recs = [office_record(o, srcs) for o in offices]
    by_owner, by_type = defaultdict(list), defaultdict(list)
    for r in recs:
        by_owner[r["commune_code"] or r["province_code"]].append(r)
        by_type[r["type"]].append(r)
    generated = max((s["checked_date"] for r in recs for s in r["sources"]), default="")
    units_by_prov = defaultdict(list)
    for c, u in sorted(units.items()):
        units_by_prov[u["province_code"]].append(u)

    write(root / "index.json", {
        "name": "Vietnam administrative database API",
        "version": VERSION, "generated": generated, "license": "CC-BY-4.0",
        "note": "Địa giới 2 cấp từ 1/7/2025. Mỗi cơ quan ghi nguồn; văn bản gốc luôn có giá trị cao hơn.",
        "counts": {"provinces": len(prov), "communes": len(units), "offices": len(recs)},
        "office_types": {k: v[0] for k, v in OFFICE_TYPES.items()},
        "endpoints": {
            "provinces": "provinces.json",
            "province": "provinces/{province_code}.json",
            "communes": "communes.json",
            "commune": "communes/{commune_code}.json",
            "offices_by_type": "offices/{office_type}.json",
        },
    })
    write(root / "provinces.json", [{**province_brief(p), "commune_count": len(units_by_prov[c])}
                                    for c, p in sorted(prov.items())])
    write(root / "communes.json", [{"code": u["unit_code"], "name": u["unit_name"], "full_name": u["unit_full_name"],
                                    "type": u["unit_type"], "province_code": u["province_code"]}
                                   for c, u in sorted(units.items())])
    for c, p in prov.items():
        write(root / "provinces" / f"{c}.json", {
            **province_brief(p),
            "offices": by_owner.get(c, []),
            "communes": [{**commune_brief(u), "office_types": sorted({r["type"] for r in by_owner.get(u["unit_code"], [])})}
                         for u in units_by_prov[c]],
        })
    for c, u in units.items():
        write(root / "communes" / f"{c}.json", {
            **commune_brief(u), "province": province_brief(prov[u["province_code"]]),
            "offices": by_owner.get(c, []),
        })
    for t in OFFICE_TYPES:
        write(root / "offices" / f"{t}.json", by_type.get(t, []))
    return len(prov), len(units), len(recs)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else DIST / "api"
    n = build(out if out.is_absolute() else ROOT / out)
    print(f"API {VERSION}: {n[0]} tỉnh, {n[1]} xã, {n[2]} cơ quan -> {out}/{VERSION}")
