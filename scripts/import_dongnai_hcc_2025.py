"""Chuyển bản chép danh sách địa chỉ Trung tâm phục vụ hành chính công 95 xã, phường tỉnh
Đồng Nai sang data/offices/75-dong-nai.csv.

Bản chép: data/raw/75-dong-nai/ttpvhcc-dong-nai-2025.csv, chép từ bài "Địa chỉ cụ thể 95 xã,
phường của tỉnh Đồng Nai mới từ 1/7" (Báo Đại biểu Nhân dân, 29/6/2025), đưa lại danh sách
do Chủ tịch UBND tỉnh Đồng Nai công bố.

Dòng nào địa chỉ còn ghi cấp cũ "thị trấn" thì chưa nạp, vì địa chỉ theo địa chính 2 cấp phải
được xác nhận lại; các dòng này được in ra khi chạy và ghi trong data/raw/README.md.
Tên đơn vị ghi theo văn bản lúc 7/2025; 10 xã đã thành phường từ 30/4/2026 vẫn khớp theo tên.

    python scripts/import_dongnai_hcc_2025.py
"""
import sys
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from vn_text import norm_name

SRC = ROOT / "data" / "raw" / "75-dong-nai" / "ttpvhcc-dong-nai-2025.csv"
OUT = OFFICES_DIR / "75-dong-nai.csv"
SOURCE_ID, CHECKED = "dni-hcc-95-2025", "2026-12-23"
ALIAS = {"đăk nhau": "đak nhau"}  # văn bản viết "Đăk", danh mục Cục Thống kê viết "Đak"
OLD_LEVEL = ("thị trấn", "huyện", "quận", "thị xã")


def main():
    _, units, _ = load_ref()
    by_name = {norm_name(u["unit_name"]): u for u in units.values() if u["province_code"] == "75"}
    out, problems, skipped = [], [], []
    for r in read_csv(SRC):
        key = norm_name(r["ten_don_vi"])
        u = by_name.get(ALIAS.get(key, key))
        if not u:
            problems.append(f"STT {r['stt']}: không khớp '{r['ten_don_vi']}'")
            continue
        if any(w in r["dia_chi_ttpvhcc"].lower() for w in OLD_LEVEL):
            skipped.append(f"STT {r['stt']} {r['ten_don_vi']}: {r['dia_chi_ttpvhcc']}")
            continue
        out.append({f: "" for f in OFFICE_FIELDS} | {
            "office_id": f"{u['unit_code']}-hcc-1", "level": "xa", "province_code": "75",
            "unit_code": u["unit_code"], "unit_name": u["unit_name"], "office_type": "hcc",
            "address": r["dia_chi_ttpvhcc"], "source_id": SOURCE_ID, "checked_date": CHECKED,
            "verification": "transcribed"})
    out.append({f: "" for f in OFFICE_FIELDS} | {
        "office_id": "75-hcc-1", "level": "tinh", "province_code": "75", "office_type": "hcc",
        "name": "Trung tâm Phục vụ hành chính công tỉnh Đồng Nai",
        "address": "225, đường Võ Thị Sáu, khu phố 7, phường Trấn Biên", "source_id": SOURCE_ID,
        "checked_date": CHECKED, "verification": "transcribed"})
    if problems:
        sys.exit("\n".join(problems))
    replace_source_rows(OUT, SOURCE_ID, out, OFFICE_FIELDS)
    print(f"Đã ghi {len(out)} trung tâm hành chính công vào {OUT.relative_to(ROOT)}")
    if skipped:
        print("Chưa nạp vì địa chỉ còn cấp cũ:\n  " + "\n  ".join(skipped))


if __name__ == "__main__":
    main()
