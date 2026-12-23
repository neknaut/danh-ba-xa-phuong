"""Gộp dữ liệu thành dist/ và cập nhật COVERAGE.md. Dừng nếu dữ liệu còn lỗi.

    python scripts/build.py

- dist/offices.json: mỗi cơ quan một bản ghi, kèm `address_full` (địa chỉ + tên tỉnh)
  và `provenance` (nguồn, ngày đối chiếu, mức xác minh cho từng cột)
- dist/offices.csv: bản phẳng của offices.json
- dist/directory.json: tỉnh -> cơ quan cấp tỉnh + xã -> cơ quan cấp xã
- dist/site-data.json: dữ liệu gọn cho trang xem (site/)
- COVERAGE.md: độ phủ theo tỉnh
"""
import json
import sys
from collections import defaultdict

from common import ROOT, DIST, OFFICE_TYPES, VALUE_FIELDS, VILLAGES_CSV, read_csv, write_csv, load_ref
from validate import run
from offices import merge
from vn_text import nfc

FLAT_FIELDS = (["office_id", "level", "province_code", "province_name", "unit_code", "unit_name",
                "office_type"] + VALUE_FIELDS + ["address_full", "source_ids", "checked_date", "notes"])


def address_full(o, prov, units):
    """Thêm tên tỉnh vào cuối địa chỉ nếu nguồn chưa ghi.

    Không tự thêm tên xã/phường: trụ sở có thể nằm ở đơn vị khác (ví dụ hai phường
    dùng chung một trụ sở), nên chỉ giữ tên xã/phường mà nguồn đã ghi.
    """
    if not o["address"]:
        return ""
    parts = [o["address"]]
    p = prov.get(o["province_code"], {}).get("province_full_name", "")
    if p and nfc(p).lower() not in nfc(o["address"]).lower():
        parts.append(p)
    return ", ".join(parts)


def main():
    rows, errors = run()
    if errors:
        print("\n".join(errors))
        sys.exit(f"Còn {len(errors)} lỗi, chạy scripts/validate.py để xem. Chưa build.")
    prov, units, srcs = load_ref()
    offices = merge(rows, [])
    for o in offices:
        o["province_name"] = prov.get(o["province_code"], {}).get("province_name", "")
        o["address_full"] = address_full(o, prov, units)

    DIST.mkdir(exist_ok=True)
    (DIST / "offices.json").write_text(json.dumps(offices, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    flat = []
    for o in offices:
        p = o["provenance"].values()
        flat.append({**{k: o.get(k, "") for k in FLAT_FIELDS},
                     "source_ids": ";".join(sorted({x["source_id"] for x in p})),
                     "checked_date": max((x["checked_date"] for x in p), default="")})
    write_csv(DIST / "offices.csv", flat, FLAT_FIELDS)

    by_owner = defaultdict(list)
    for o in offices:
        by_owner[o["unit_code"] or o["province_code"]].append(o["office_id"])
    directory = []
    for pc, p in sorted(prov.items()):
        directory.append({
            **p, "offices": by_owner.get(pc, []),
            "units": [{**u, "offices": by_owner.get(uc, [])}
                      for uc, u in sorted(units.items()) if u["province_code"] == pc],
        })
    (DIST / "directory.json").write_text(json.dumps(directory, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    n_villages = defaultdict(int)
    for r in (read_csv(VILLAGES_CSV) if VILLAGES_CSV.exists() else []):
        n_villages[r["unit_code"]] += 1
    site = {
        "generated": max([o["provenance"][k]["checked_date"] for o in offices for k in o["provenance"]] or [""]),
        "office_types": {k: v[0] for k, v in OFFICE_TYPES.items()},
        "provinces": [{"code": c, "name": p["province_name"], "full": p["province_full_name"], "type": p["province_type"]}
                      for c, p in sorted(prov.items())],
        "communes": [{"code": c, "name": u["unit_name"], "full": u["unit_full_name"], "type": u["unit_type"],
                      "p": u["province_code"], **({"island": True} if u.get("is_island") == "true" else {}),
                      **({"postal": u["postal_code"]} if u.get("postal_code") else {}),
                      **({"v": n_villages[c]} if n_villages.get(c) else {})}
                     for c, u in sorted(units.items())],
        "offices": [{k: v for k, v in o.items() if v not in ("", None, {})} for o in offices],
        "sources": {sid: {k: s[k] for k in ("issuer", "doc_number", "issued_date", "title", "url", "kind") if s[k]}
                    for sid, s in srcs.items()},
    }
    (DIST / "site-data.json").write_text(json.dumps(site, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")

    cov = defaultdict(lambda: defaultdict(set))
    for o in offices:
        cov[o["province_code"]][o["office_type"]].add(o["unit_code"] or o["province_code"])
    n_units = defaultdict(int)
    for u in units.values():
        n_units[u["province_code"]] += 1
    types = list(OFFICE_TYPES)
    lines = ["# Độ phủ dữ liệu / Coverage", "",
             "Tự sinh bởi `scripts/build.py`. Mỗi ô: số xã (hoặc tỉnh) đã có ít nhất một cơ quan loại đó.", "",
             "| Mã | Tỉnh/thành | Số xã | " + " | ".join(t for t in types) + " |",
             "|---|---|---:|" + "---:|" * len(types)]
    codes = sorted(set(prov) | set(cov))
    for pc in codes:
        cells = [str(len(cov[pc][t])) if cov[pc][t] else "·" for t in types]
        lines.append(f"| {pc} | {prov.get(pc, {}).get('province_name', '')} | {n_units.get(pc, '')} | " + " | ".join(cells) + " |")
    if not codes:
        lines.append("| | Chưa có dữ liệu | | " + " | ".join("·" for _ in types) + " |")
    lines += ["", "Chú thích cột: " + "; ".join(f"`{k}` = {v[0]}" for k, v in OFFICE_TYPES.items()) + "."]
    (ROOT / "COVERAGE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(offices)} cơ quan; {len(units)} đơn vị cấp xã và {len(prov)} tỉnh trong danh mục.")


if __name__ == "__main__":
    main()
