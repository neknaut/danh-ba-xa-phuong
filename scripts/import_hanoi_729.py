"""Chuyển bản chép Thông báo 729/TB-UBND (UBND TP Hà Nội, 25/6/2025) sang data/offices/01-ha-noi.csv.

Bản chép nguyên văn: data/raw/01-ha-noi/729-TB-UBND-2025.csv (giữ nguyên chính tả văn bản).
Chỉ lấy trụ sở UBND (dòng "ubnd", và dòng "chung" = trụ sở chung Đảng ủy - UBND).
Cần data/reference/units.csv (xem data/reference/README.md) để gán mã xã.

    python scripts/import_hanoi_729.py
"""
import sys
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, write_csv, load_ref
from vn_text import norm_name

SRC = ROOT / "data" / "raw" / "01-ha-noi" / "729-TB-UBND-2025.csv"
OUT = OFFICES_DIR / "01-ha-noi.csv"
SOURCE_ID, CHECKED = "hn-729-2025", "2026-12-23"


def main():
    _, units, _ = load_ref()
    by_name = {norm_name(u["unit_name"]): u for u in units.values() if u["province_code"] == "01"}
    if not by_name:
        sys.exit("Chưa có danh mục xã của Hà Nội (mã 01) trong data/reference/units.csv.")
    out, missing = [], []
    for r in read_csv(SRC):
        if r["tru_so"] not in ("ubnd", "chung"):
            continue
        u = by_name.get(norm_name(r["ten_don_vi"]))
        if not u:
            missing.append(r["ten_don_vi"])
            continue
        out.append({f: "" for f in OFFICE_FIELDS} | {
            "office_id": f"{u['unit_code']}-ubnd-1", "level": "xa", "province_code": "01",
            "unit_code": u["unit_code"], "unit_name": u["unit_name"], "office_type": "ubnd",
            "address": r["dia_chi_hien_nay"], "source_id": SOURCE_ID, "checked_date": CHECKED,
            "verification": "transcribed",
            "notes": "Trụ sở chung Đảng ủy - UBND" if r["tru_so"] == "chung" else "",
        })
    if missing:
        sys.exit(f"Không khớp được tên với danh mục: {missing}")
    write_csv(OUT, sorted(out, key=lambda r: r["office_id"]), OFFICE_FIELDS)
    print(f"Đã ghi {len(out)} trụ sở UBND vào {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
