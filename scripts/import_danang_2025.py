"""Chuyển bản chép thông báo địa chỉ trụ sở UBND và Trung tâm phục vụ hành chính công của
94 đơn vị cấp xã TP Đà Nẵng sang data/offices/48-da-nang.csv.

Bản chép: data/raw/48-da-nang/ubnd-da-nang-tru-so-2025.csv, chép từ bài "Đà Nẵng: Công bố địa
chỉ trụ sở UBND 94 xã và Trung tâm hành chính công mới" (Tạp chí Thương hiệu và Công luận,
29/6/2025), đưa lại thông báo do Chủ tịch UBND TP Đà Nẵng ký. Cột trung_tam_hcc ghi
"cùng địa chỉ" khi văn bản nói trung tâm ở cùng trụ sở UBND. Số điện thoại là số văn bản
công bố cho từng đơn vị, không nói rõ của UBND hay của trung tâm, nên ghi cho cả hai.

    python scripts/import_danang_2025.py
"""
import sys
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from vn_text import norm_name

SRC = ROOT / "data" / "raw" / "48-da-nang" / "ubnd-da-nang-tru-so-2025.csv"
OUT = OFFICES_DIR / "48-da-nang.csv"
SOURCE_ID, CHECKED = "dn-ubnd-94-2025", "2026-12-23"
PHONE_NOTE = "Số điện thoại công bố cho đơn vị, văn bản không ghi riêng của UBND hay của trung tâm"


def main():
    _, units, _ = load_ref()
    by_name = {norm_name(u["unit_name"]): u for u in units.values() if u["province_code"] == "48"}
    out, problems = [], []
    for r in read_csv(SRC):
        u = by_name.get(norm_name(r["ten_don_vi"]))
        if not u or not r["ten_don_vi"].startswith(u["unit_type"]):
            problems.append(f"không khớp '{r['ten_don_vi']}'")
            continue
        base = {f: "" for f in OFFICE_FIELDS} | {
            "level": "xa", "province_code": "48", "unit_code": u["unit_code"], "unit_name": u["unit_name"],
            "phone": r["dien_thoai"], "source_id": SOURCE_ID, "checked_date": CHECKED,
            "verification": "transcribed", "notes": PHONE_NOTE if r["dien_thoai"] else ""}
        out.append(base | {"office_id": f"{u['unit_code']}-ubnd-1", "office_type": "ubnd",
                           "address": r["tru_so_ubnd"]})
        hcc = r["tru_so_ubnd"] if r["trung_tam_hcc"] == "cùng địa chỉ" else r["trung_tam_hcc"]
        if hcc:
            out.append(base | {"office_id": f"{u['unit_code']}-hcc-1", "office_type": "hcc", "address": hcc})
    if problems:
        sys.exit("\n".join(problems))
    replace_source_rows(OUT, SOURCE_ID, out, OFFICE_FIELDS)
    print(f"Đã ghi {len(out)} dòng (UBND và trung tâm hành chính công) vào {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
