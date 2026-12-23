"""Tra cứu nhanh cơ quan của một xã/phường hoặc tỉnh.

    python scripts/lookup.py "Ba Đình"
    python scripts/lookup.py 00004
    python scripts/lookup.py "Hà Nội" --tinh

Đọc dist/offices.json và data/reference/. Chạy scripts/build.py trước.
"""
import json
import sys
from common import DIST, OFFICE_TYPES, load_ref
from vn_text import norm_name


def show(offices):
    if not offices:
        print("   (chưa có dữ liệu)")
    for o in offices:
        print(f"   [{OFFICE_TYPES[o['office_type']][0]}] {o['name'] or ''}".rstrip())
        for f in ("address_full", "phone", "email", "website", "working_hours", "reception_schedule"):
            if o.get(f):
                print(f"      {f}: {o[f]}")
        srcs = sorted({p["source_id"] for p in o["provenance"].values()})
        print(f"      nguồn: {', '.join(srcs)}")


def main(q, province_level):
    prov, units, _ = load_ref()
    offices = json.loads((DIST / "offices.json").read_text(encoding="utf-8"))
    if province_level:
        hits = [p for p in prov.values() if norm_name(p["province_name"]) == norm_name(q) or p["province_code"] == q]
        for p in hits:
            print(f"{p['province_full_name']} ({p['province_code']})")
            show([o for o in offices if o["level"] == "tinh" and o["province_code"] == p["province_code"]])
    else:
        hits = [u for u in units.values() if u["unit_code"] == q or norm_name(u["unit_name"]) == norm_name(q)]
        for u in hits:
            p = prov.get(u["province_code"], {}).get("province_full_name", u["province_code"])
            print(f"{u['unit_full_name']}, {p} ({u['unit_code']})")
            show([o for o in offices if o["unit_code"] == u["unit_code"]])
    if not hits:
        sys.exit("Không tìm thấy.")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--tinh"]
    if len(args) != 1:
        sys.exit(__doc__)
    main(args[0], "--tinh" in sys.argv)
