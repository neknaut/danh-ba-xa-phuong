"""Tạo bản ghi và chỉ mục thôn cho API."""
from collections import defaultdict
from common import VILLAGE_TYPES, read_csv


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


def village_indexes(srcs, counts_path, provinces_path, names_path):
    villages = {r["unit_code"]: {"count": int(r["count_after"]),
                                 "count_before": int(r["count_before"]) if r["count_before"] else None,
                                 "source_id": r["source_id"]}
                for r in (read_csv(counts_path) if counts_path.exists() else [])}
    prov_villages = {r["province_code"]: {"count": int(r["count_after"]),
                                          "count_before": int(r["count_before"]) if r["count_before"] else None,
                                          "status": r["status"], "as_of": r["as_of"], "source_id": r["source_id"]}
                     for r in (read_csv(provinces_path) if provinces_path.exists() else [])}
    vrecs = [village_record(r, srcs) for r in (read_csv(names_path) if names_path.exists() else [])]
    v_by_commune, v_by_prov = defaultdict(list), defaultdict(list)
    for v in vrecs:
        v_by_commune[v["commune_code"]].append(v)
        v_by_prov[v["province_code"]].append(v)
    for c, items in v_by_commune.items():
        villages[c] = (villages.get(c) or {"count": len(items), "count_before": None,
                                           "source_id": items[0]["source"]["id"]}) | {"items": items}
    for v in villages.values():
        v.setdefault("items", None)
    return villages, prov_villages, vrecs, v_by_commune, v_by_prov
