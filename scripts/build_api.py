"""Dựng API JSON tĩnh (đăng qua GitHub Pages) từ danh mục và dist/offices.json.

    python scripts/build.py                    # tạo dist/offices.json trước
    python scripts/build_api.py [thư mục ra]   # mặc định: dist/api

Đường dẫn theo kiểu tài nguyên, tính từ <thư mục ra>/v1 (mô tả đủ trong openapi.json):

    GET index.json                          thông tin chung, số lượng, danh sách endpoint
    GET openapi.json                        mô tả OpenAPI 3.1
    GET office-types.json                   các loại cơ quan
    GET provinces.json                      34 tỉnh, thành phố
    GET provinces/{province}.json           một tỉnh
    GET provinces/{province}/communes.json  xã, phường, đặc khu của tỉnh (cho dropdown)
    GET provinces/{province}/offices.json   cơ quan cấp tỉnh
    GET provinces/{province}/villages.json  thôn, tổ dân phố của tỉnh (các xã đã có danh sách tên)
    GET communes.json                       mọi xã, phường, đặc khu
    GET communes/{commune}.json             một xã, kèm tỉnh
    GET communes/{commune}/offices.json     cơ quan cấp xã
    GET communes/{commune}/villages.json    thôn, tổ dân phố của xã (loại, tên, sắp xếp từ đâu, nguồn)
    GET villages.json                       mọi thôn, tổ dân phố đã có tên
    GET village-types.json                  các loại thôn, tổ dân phố (thôn, tổ dân phố, ấp, khóm, bản...)
    GET offices/{office}.json               một cơ quan
    GET office-types/{type}/offices.json    mọi cơ quan một loại
    GET offices.json                        mọi cơ quan
    GET meta.json                           phiên bản, ngày cập nhật, số bản ghi
    GET sources.json                        nguồn (văn bản, trang nhà nước) mà dữ liệu dẫn tới
    GET changes.json                        thay đổi địa giới sau 1/7/2025 (data/units/changes.csv)
    GET search-index.json                   tên tỉnh, xã, cơ quan có dấu và không dấu, để lọc phía client
    GET export/units.json, units.csv        tỉnh + xã dạng phẳng
    GET export/units-tree.json              xã lồng trong tỉnh
    GET export/offices.json, offices.csv    toàn bộ cơ quan
    GET geo/provinces.geojson               ranh giới 34 tỉnh (OpenStreetMap, ODbL)
    GET geo/provinces/{province}.geojson    ranh giới một tỉnh
    GET geo/provinces/{province}/communes.geojson  ranh giới các xã của tỉnh

Danh sách trả về mảng JSON; một tài nguyên trả về đối tượng. Mỗi bản ghi có `links` trỏ tới
tài nguyên liên quan (đường dẫn tương đối với gốc v1). Trường không có giá trị ghi `null`.
Mọi cơ quan ghi kèm `sources`.
"""
import csv
import io
import json
import re
import shutil
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

from common import (ROOT, DIST, OFFICE_TYPES, VALUE_FIELDS, VILLAGE_COUNTS_CSV, VILLAGE_PROVINCE_CSV, VILLAGES_CSV,
                    VILLAGE_TYPES, load_ref, read_csv)

VERSION = "v1"
LINKS = {
    "meta": "meta.json", "openapi": "openapi.json", "provinces": "provinces.json",
    "province": "provinces/{province}.json", "province_communes": "provinces/{province}/communes.json",
    "province_offices": "provinces/{province}/offices.json", "communes": "communes.json",
    "commune": "communes/{commune}.json", "commune_offices": "communes/{commune}/offices.json",
    "offices": "offices.json", "office": "offices/{office}.json", "office_types": "office-types.json",
    "offices_by_type": "office-types/{type}/offices.json", "sources": "sources.json", "changes": "changes.json",
    "search_index": "search-index.json", "export_units": "export/units.json",
    "export_units_csv": "export/units.csv", "export_units_tree": "export/units-tree.json",
    "export_offices": "export/offices.json", "export_offices_csv": "export/offices.csv",
    "geo_provinces": "geo/provinces.geojson", "geo_province": "geo/provinces/{province}.geojson",
    "geo_province_communes": "geo/provinces/{province}/communes.geojson",
    "villages": "villages.json", "village_types": "village-types.json",
    "province_villages": "provinces/{province}/villages.json", "commune_villages": "communes/{commune}/villages.json",
}
BASE_URL = f"https://neknaut.github.io/vietnam-administrative-database/api/{VERSION}"
LEVEL = {"tinh": "province", "xa": "commune"}


def province_ref(p):
    return {"code": p["province_code"], "name": p["province_name"], "full_name": p["province_full_name"],
            "type": p["province_type"], "name_en": p["name_en"], "full_name_en": p["full_name_en"]}


def province_links(c):
    return {"self": f"provinces/{c}.json", "communes": f"provinces/{c}/communes.json",
            "offices": f"provinces/{c}/offices.json", "villages": f"provinces/{c}/villages.json"}


def commune_ref(u):
    return {"code": u["unit_code"], "name": u["unit_name"], "full_name": u["unit_full_name"], "type": u["unit_type"],
            "province_code": u["province_code"]}


def commune_links(c, pc):
    return {"self": f"communes/{c}.json", "offices": f"communes/{c}/offices.json",
            "villages": f"communes/{c}/villages.json", "province": f"provinces/{pc}.json"}


def village_record(r, srcs):
    """Một thôn, tổ dân phố: loại, tên, các thôn cũ hợp thành, nguồn.
    formed_from ghi "giữ nguyên" khi không sắp xếp; để trống khi nguồn không ghi (formed_from, unchanged = null)."""
    s = srcs.get(r["source_id"], {})
    type_name = VILLAGE_TYPES[r["village_type"]]
    return {"type": r["village_type"], "type_name": type_name, "name": r["village_name"],
            "full_name": f"{type_name} {r['village_name']}", "commune_code": r["unit_code"],
            "province_code": r["province_code"],
            "formed_from": ([x.strip() for x in r["formed_from"].split(";") if x.strip()]
                            if r["formed_from"] not in ("", "giữ nguyên") else None),
            "unchanged": True if r["formed_from"] == "giữ nguyên" else (False if r["formed_from"] else None),
            "source": {"id": r["source_id"], "title": s.get("title", ""), "issuer": s.get("issuer", ""),
                       "doc_number": s.get("doc_number", ""), "issued_date": s.get("issued_date", ""),
                       "url": s.get("url", ""), "kind": s.get("kind", "")},
            "links": {"commune": f"communes/{r['unit_code']}.json"}}


def office_record(o, srcs):
    out = {"id": o["office_id"], "level": LEVEL[o["level"]], "type": o["office_type"],
           "type_name": OFFICE_TYPES[o["office_type"]][0], "province_code": o["province_code"],
           "commune_code": o.get("unit_code") or None}
    for k in VALUE_FIELDS:
        out[k] = o.get(k) or None
    for k in ("latitude", "longitude"):
        if out[k] is not None:
            out[k] = float(out[k])
    out["address_full"] = o.get("address_full") or None
    out["notes"] = o.get("notes") or None
    seen, sources = set(), []
    for pv in o["provenance"].values():
        sid = pv["source_id"]
        if sid in seen:
            continue
        seen.add(sid)
        s = srcs.get(sid, {})
        sources.append({"id": sid, "title": s.get("title", ""), "issuer": s.get("issuer", ""),
                        "doc_number": s.get("doc_number", ""), "url": s.get("url", ""),
                        "checked_date": pv["checked_date"], "verification": pv["verification"]})
    out["sources"] = sources
    owner = f"communes/{o['unit_code']}.json" if o.get("unit_code") else f"provinces/{o['province_code']}.json"
    out["links"] = {"self": f"offices/{o['office_id']}.json", "owner": owner}
    return out


def fold(s):
    """Bỏ dấu, chữ thường: 'Phường Ba Đình' -> 'phuong ba dinh' (để tìm không dấu)."""
    s = unicodedata.normalize("NFD", s or "").replace("đ", "d").replace("Đ", "D")
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", s).strip().lower()


def write_text_csv(path, rows, fields):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(buf.getvalue(), encoding="utf-8")


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def openapi(counts):
    def obj(props, required=None):
        return {"type": "object", "properties": props, **({"required": required} if required else {})}
    s, n, nn = {"type": "string"}, {"type": "integer"}, {"type": ["string", "null"]}
    links = {"type": "object", "additionalProperties": {"type": "string"},
             "description": "Đường dẫn tương đối với gốc v1"}
    schemas = {
        "Province": obj({"code": s, "name": s, "full_name": s, "type": s, "name_en": s, "full_name_en": s,
                         "commune_count": n, "links": links,
                         "villages": {"type": ["object", "null"],
                                      "description": "Tổng thôn, tổ dân phố của tỉnh (status: done | plan)"}},
                        ["code", "name", "full_name"]),
        "Commune": obj({"code": s, "name": s, "full_name": s, "type": s, "province_code": s, "links": links},
                       ["code", "name", "full_name", "province_code"]),
        "CommuneDetail": {"allOf": [{"$ref": "#/components/schemas/Commune"}, obj({
            "name_en": s, "full_name_en": s, "postal_code": nn, "is_island": {"type": "boolean"},
            "province": {"$ref": "#/components/schemas/Province"},
            "office_types": {"type": "array", "items": s},
            "villages": {"type": ["object", "null"], "description": "Số thôn, tổ dân phố (null: chưa có nguồn)",
                         "properties": {"count": n, "count_before": {"type": ["integer", "null"]}, "source_id": s,
                                        "items": {"type": ["array", "null"],
                                                  "items": {"$ref": "#/components/schemas/Village"},
                                                  "description": "Danh sách tên (null: chưa chép)"}}}})]},
        "Village": obj({"type": {"enum": list(VILLAGE_TYPES)}, "type_name": s, "name": s, "full_name": s,
                        "commune_code": s, "province_code": s,
                        "formed_from": {"type": ["array", "null"], "items": s,
                                        "description": "Thôn, tổ dân phố cũ hợp thành; null nếu giữ nguyên hoặc nguồn không ghi"},
                        "unchanged": {"type": ["boolean", "null"],
                                      "description": "true: giữ nguyên; false: hình thành do sắp xếp; null: nguồn không ghi"}, "source": {"type": "object"}, "links": links},
                       ["type", "name", "full_name", "commune_code", "source"]),
        "Source": obj({"id": s, "title": s, "issuer": s, "doc_number": s, "url": s, "checked_date": s,
                       "verification": s}),
        "Office": obj({"id": s, "level": {"enum": ["province", "commune"]}, "type": s, "type_name": s,
                       "province_code": s, "commune_code": nn,
                       **{k: ({"type": ["number", "null"]} if k in ("latitude", "longitude") else nn)
                          for k in VALUE_FIELDS},
                       "address_full": nn, "notes": nn,
                       "sources": {"type": "array", "items": {"$ref": "#/components/schemas/Source"}},
                       "links": links}, ["id", "level", "type", "province_code", "sources"]),
        "OfficeType": obj({"code": s, "name": s, "levels": {"type": "array", "items": s}, "count": n,
                           "links": links}),
    }

    def resp(name, many=False):
        sch = {"$ref": f"#/components/schemas/{name}"}
        if many:
            sch = {"type": "array", "items": sch}
        return {"200": {"description": "OK", "content": {"application/json": {"schema": sch}}},
                "404": {"description": "Không có mã này"}}

    def param(name, desc, example, schema=None):
        return {"name": name, "in": "path", "required": True, "description": desc, "schema": schema or s,
                "example": example}
    pp = param("province", "Mã tỉnh 2 chữ số", "01")
    cp = param("commune", "Mã xã 5 chữ số", "00004")
    paths = {
        "/provinces.json": {"get": {"summary": "34 tỉnh, thành phố", "responses": resp("Province", True)}},
        "/provinces/{province}.json": {"get": {"summary": "Một tỉnh", "parameters": [pp],
                                               "responses": resp("Province")}},
        "/provinces/{province}/communes.json": {"get": {"summary": "Xã, phường, đặc khu của tỉnh",
                                                        "parameters": [pp], "responses": resp("Commune", True)}},
        "/provinces/{province}/offices.json": {"get": {"summary": "Cơ quan cấp tỉnh", "parameters": [pp],
                                                       "responses": resp("Office", True)}},
        "/communes.json": {"get": {"summary": "Mọi xã, phường, đặc khu", "responses": resp("Commune", True)}},
        "/communes/{commune}.json": {"get": {"summary": "Một xã", "parameters": [cp],
                                             "responses": resp("CommuneDetail")}},
        "/communes/{commune}/offices.json": {"get": {"summary": "Cơ quan cấp xã", "parameters": [cp],
                                                     "responses": resp("Office", True)}},
        "/communes/{commune}/villages.json": {"get": {"summary": "Thôn, tổ dân phố của xã", "parameters": [cp],
                                                      "responses": resp("Village", True)}},
        "/provinces/{province}/villages.json": {"get": {"summary": "Thôn, tổ dân phố của tỉnh (xã đã có tên)",
                                                        "parameters": [pp], "responses": resp("Village", True)}},
        "/villages.json": {"get": {"summary": "Mọi thôn, tổ dân phố đã có tên", "responses": resp("Village", True)}},
        "/offices/{office}.json": {"get": {"summary": "Một cơ quan",
                                           "parameters": [param("office", "Mã cơ quan", "00004-cong_an-1")],
                                           "responses": resp("Office")}},
        "/office-types.json": {"get": {"summary": "Các loại cơ quan", "responses": resp("OfficeType", True)}},
        "/office-types/{type}/offices.json": {"get": {
            "summary": "Mọi cơ quan một loại",
            "parameters": [param("type", "Loại cơ quan", "cong_an", {"enum": list(OFFICE_TYPES)})],
            "responses": resp("Office", True)}},
    }
    def plain(summary, schema=None, media="application/json"):
        return {"get": {"summary": summary, "responses": {"200": {"description": "OK", "content": {
            media: {"schema": schema or {"type": "object"}}}}}}}
    paths |= {
        "/village-types.json": plain("Các loại thôn, tổ dân phố", {"type": "array", "items": {"type": "object"}}),
        "/meta.json": plain("Phiên bản dữ liệu, ngày cập nhật, số bản ghi"),
        "/openapi.json": plain("Tài liệu OpenAPI này"),
        "/offices.json": plain("Mọi cơ quan", {"type": "array", "items": {"$ref": "#/components/schemas/Office"}}),
        "/sources.json": plain("Nguồn dữ liệu", {"type": "array", "items": {"type": "object"}}),
        "/historical/provinces-2025-07-01.json": plain("Đối chiếu tên tỉnh cũ và số liệu tại ngày 01/07/2025", {"type": "object"}),
        "/changes.json": plain("Thay đổi địa giới sau 1/7/2025", {"type": "array", "items": {"type": "object"}}),
        "/search-index.json": plain("Chỉ mục tìm kiếm có dấu và không dấu (lọc phía client)",
                                    {"type": "array", "items": {"type": "object"}}),
        "/export/units.json": plain("Tỉnh và xã dạng phẳng", {"type": "array", "items": {"type": "object"}}),
        "/export/units.csv": plain("Tỉnh và xã dạng phẳng, CSV", {"type": "string"}, "text/csv"),
        "/export/units-tree.json": plain("Xã lồng trong tỉnh", {"type": "array", "items": {"type": "object"}}),
        "/export/offices.json": plain("Toàn bộ cơ quan", {"type": "array",
                                                          "items": {"$ref": "#/components/schemas/Office"}}),
        "/export/offices.csv": plain("Toàn bộ cơ quan, CSV", {"type": "string"}, "text/csv"),
        "/geo/provinces.geojson": plain("Ranh giới 34 tỉnh (OpenStreetMap, ODbL)", None, "application/geo+json"),
        "/geo/provinces/{province}.geojson": {"get": {**plain("Ranh giới một tỉnh", None, "application/geo+json")[
            "get"], "parameters": [pp]}},
        "/geo/provinces/{province}/communes.geojson": {"get": {**plain(
            "Ranh giới các xã của tỉnh", None, "application/geo+json")["get"], "parameters": [pp]}},
    }
    return {"openapi": "3.1.0",
            "info": {"title": "Vietnam administrative database API", "version": VERSION,
                     "license": {"name": "CC-BY-4.0", "identifier": "CC-BY-4.0"},
                     "description": ("API JSON tĩnh, chỉ GET. Địa giới 2 cấp từ 1/7/2025: "
                                     f"{counts['provinces']} tỉnh, {counts['communes']} xã. Mỗi cơ quan ghi nguồn.")},
            "servers": [{"url": BASE_URL}], "paths": paths, "components": {"schemas": schemas}}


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
    units_by_prov = defaultdict(list)
    for _, u in sorted(units.items()):
        units_by_prov[u["province_code"]].append(u)
    villages = {r["unit_code"]: {"count": int(r["count_after"]),
                                 "count_before": int(r["count_before"]) if r["count_before"] else None,
                                 "source_id": r["source_id"]}
                for r in (read_csv(VILLAGE_COUNTS_CSV) if VILLAGE_COUNTS_CSV.exists() else [])}
    prov_villages = {r["province_code"]: {"count": int(r["count_after"]),
                                          "count_before": int(r["count_before"]) if r["count_before"] else None,
                                          "status": r["status"], "as_of": r["as_of"], "source_id": r["source_id"]}
                     for r in (read_csv(VILLAGE_PROVINCE_CSV) if VILLAGE_PROVINCE_CSV.exists() else [])}
    vrecs = [village_record(r, srcs) for r in (read_csv(VILLAGES_CSV) if VILLAGES_CSV.exists() else [])]
    v_by_commune, v_by_prov = defaultdict(list), defaultdict(list)
    for v in vrecs:
        v_by_commune[v["commune_code"]].append(v)
        v_by_prov[v["province_code"]].append(v)
    for c, items in v_by_commune.items():
        villages[c] = (villages.get(c) or {"count": len(items), "count_before": None,
                                           "source_id": items[0]["source"]["id"]}) | {"items": items}
    for v in villages.values():
        v.setdefault("items", None)
    generated = max((s["checked_date"] for r in recs for s in r["sources"]), default="")
    counts = {"provinces": len(prov), "communes": len(units), "offices": len(recs)}

    def province_item(c, p):
        return province_ref(p) | {"commune_count": len(units_by_prov[c]), "villages": prov_villages.get(c),
                                  "links": province_links(c)}

    def commune_item(u):
        return commune_ref(u) | {"links": commune_links(u["unit_code"], u["province_code"])}

    write(root / "index.json", {
        "name": "Vietnam administrative database API", "version": VERSION, "base_url": BASE_URL,
        "generated": generated, "license": "CC-BY-4.0", "counts": counts,
        "note": "Địa giới 2 cấp từ 1/7/2025. Mỗi cơ quan ghi nguồn; văn bản gốc luôn có giá trị cao hơn.",
        "links": LINKS,
    })
    spec = openapi(counts)
    write(root / "openapi.json", spec)
    write(root / "openapi.yaml", spec)  # JSON cũng là YAML 1.2 hợp lệ
    write(root / "office-types.json", [
        {"code": k, "name": v[0], "levels": sorted(LEVEL[x] for x in v[1]), "count": len(by_type.get(k, [])),
         "links": {"offices": f"office-types/{k}/offices.json"}} for k, v in OFFICE_TYPES.items()])
    write(root / "provinces.json", [province_item(c, p) for c, p in sorted(prov.items())])
    write(root / "communes.json", [commune_item(u) for _, u in sorted(units.items())])
    for c, p in prov.items():
        write(root / "provinces" / f"{c}.json", province_item(c, p))
        write(root / "provinces" / c / "communes.json", [commune_item(u) for u in units_by_prov[c]])
        write(root / "provinces" / c / "offices.json", by_owner.get(c, []))
    for c, u in units.items():
        mine = by_owner.get(c, [])
        write(root / "communes" / f"{c}.json", commune_item(u) | {
            "name_en": u["name_en"], "full_name_en": u["full_name_en"], "postal_code": u.get("postal_code") or None,
            "is_island": u.get("is_island") == "true",
            "province": province_item(u["province_code"], prov[u["province_code"]]),
            "office_types": sorted({r["type"] for r in mine}), "villages": villages.get(c)})
        write(root / "communes" / c / "offices.json", mine)
        write(root / "communes" / c / "villages.json", v_by_commune.get(c, []))
    for c in prov:
        write(root / "provinces" / c / "villages.json", v_by_prov.get(c, []))
    write(root / "villages.json", vrecs)
    write(root / "village-types.json", [{"code": k, "name": v, "count": sum(x["type"] == k for x in vrecs)}
                                        for k, v in VILLAGE_TYPES.items()])
    for r in recs:
        write(root / "offices" / f"{r['id']}.json", r)
    for t in OFFICE_TYPES:
        write(root / "office-types" / t / "offices.json", by_type.get(t, []))
    write(root / "offices.json", recs)

    if (ROOT / "data/address_mapping/provinces-2025-07-01.csv").exists():
        from province_history import snapshot
        history = snapshot(ROOT / "data", prov, srcs)
        write(root / "historical/provinces-2025-07-01.json", history)
    used = {x["id"] for r in recs for x in r["sources"]}
    if "qh-202-pdf-2025" in srcs:
        used.add("qh-202-pdf-2025")
    used |= {p["source_id"] for p in prov.values()} | {u["source_id"] for u in units.values()}
    used |= {v["source_id"] for v in villages.values()} | {v["source_id"] for v in prov_villages.values()}
    used |= {v["source"]["id"] for v in vrecs}
    write(root / "sources.json", [{"id": sid, **{k: s.get(k, "") for k in (
        "kind", "issuer", "doc_number", "issued_date", "title", "url", "accessed_date", "notes")}}
        for sid, s in sorted(srcs.items()) if sid in used])
    changes = read_csv(ROOT / "data" / "units" / "changes.csv")
    write(root / "changes.json", [{"id": c["change_id"], "effective_date": c["effective_date"],
                                   "level": LEVEL[c["level"]], "code": c["code"], "field": c["field"],
                                   "old_value": c["old_value"], "new_value": c["new_value"],
                                   "source_id": c["source_id"], "notes": c["notes"] or None} for c in changes])
    search = [{"kind": "province", "code": c, "name": p["province_full_name"], "ascii": fold(p["province_full_name"]),
               "link": f"provinces/{c}.json"} for c, p in sorted(prov.items())]
    search += [{"kind": "commune", "code": c, "name": u["unit_full_name"], "ascii": fold(u["unit_full_name"]),
                "province_code": u["province_code"], "link": f"communes/{c}.json"} for c, u in sorted(units.items())]
    search += [{"kind": "office", "code": r["id"], "name": r["name"] or office_label(r, prov, units),
                "ascii": fold(r["name"] or office_label(r, prov, units)), "province_code": r["province_code"],
                "type": r["type"], "link": r["links"]["self"]} for r in recs]
    search += [{"kind": "village", "code": f"{v['commune_code']}:{v['full_name']}", "name": v["full_name"],
                "ascii": fold(v["full_name"]), "province_code": v["province_code"], "commune_code": v["commune_code"],
                "link": f"communes/{v['commune_code']}/villages.json"} for v in vrecs]
    write(root / "search-index.json", search)
    meta = {"name": "Vietnam administrative database API", "version": VERSION, "base_url": BASE_URL,
            "generated": generated, "effective_from": "2025-07-01", "license": "CC-BY-4.0",
            "geo_license": "ODbL-1.0 (© OpenStreetMap contributors)",
            "counts": counts | {"sources": len(used), "changes": len(changes),
                                "communes_with_village_count": len(villages),
                                "provinces_with_village_count": len(prov_villages),
                                "villages_named": len(vrecs), "communes_with_village_names": len(v_by_commune)},
            "office_counts": {t: len(by_type.get(t, [])) for t in OFFICE_TYPES},
            "repository": "https://github.com/neknaut/vietnam-administrative-database"}
    write(root / "meta.json", meta)

    flat = [{"level": "province", "code": c, "name": p["province_name"], "full_name": p["province_full_name"],
             "type": p["province_type"], "province_code": c, "name_en": p["name_en"],
             "full_name_en": p["full_name_en"], "postal_code": ""} for c, p in sorted(prov.items())]
    flat += [{"level": "commune", "code": c, "name": u["unit_name"], "full_name": u["unit_full_name"],
              "type": u["unit_type"], "province_code": u["province_code"], "name_en": u["name_en"],
              "full_name_en": u["full_name_en"], "postal_code": u.get("postal_code", "")}
             for c, u in sorted(units.items())]
    write(root / "export" / "units.json", flat)
    write_text_csv(root / "export" / "units.csv", flat, list(flat[0]))
    write(root / "export" / "units-tree.json", [
        province_ref(p) | {"communes": [commune_ref(u) | {"postal_code": u.get("postal_code") or None}
                                        for u in units_by_prov[c]]} for c, p in sorted(prov.items())])
    write(root / "export" / "offices.json", recs)
    ofields = ["id", "level", "type", "type_name", "province_code", "commune_code"] + VALUE_FIELDS + [
        "address_full", "notes", "source_ids"]
    write_text_csv(root / "export" / "offices.csv",
                   [{k: ("" if r.get(k) is None else r.get(k)) for k in ofields}
                    | {"source_ids": ";".join(x["id"] for x in r["sources"])} for r in recs], ofields)

    geo_dir = ROOT / "boundaries"
    if (geo_dir / "provinces.geojson").exists():
        g = json.loads((geo_dir / "provinces.geojson").read_text(encoding="utf-8"))
        write(root / "geo" / "provinces.geojson", g)
        head = {k: v for k, v in g.items() if k != "features"}
        for f in g["features"]:
            write(root / "geo" / "provinces" / f"{f['properties']['province_code']}.geojson", head | {"features": [f]})
        for f in sorted((geo_dir / "communes").glob("*.geojson")):
            write(root / "geo" / "provinces" / f.name[:2] / "communes.geojson",
                  json.loads(f.read_text(encoding="utf-8")))
    return counts


def office_label(r, prov, units):
    """Tên hiển thị khi nguồn không ghi tên riêng: 'Uỷ ban nhân dân Phường Ba Đình'."""
    owner = units[r["commune_code"]]["unit_full_name"] if r["commune_code"] else prov[r["province_code"]]["province_full_name"]
    return f"{r['type_name'].split(' (')[0]} {owner}"


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else DIST / "api"
    n = build(out if out.is_absolute() else ROOT / out)
    print(f"API {VERSION}: {n['provinces']} tỉnh, {n['communes']} xã, {n['offices']} cơ quan -> {out}/{VERSION}")
