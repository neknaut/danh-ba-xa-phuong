"""Sinh data/units/postal-codes.csv từ bản chép danh mục mã bưu chính.

Nguồn: Danh mục Mã bưu chính quốc gia cho đối tượng là phường, xã và đơn vị hành chính
tương đương, kèm Quyết định 2334/QĐ-BKHCN ngày 24/8/2025 (đăng trên Cổng thông tin
Bộ Khoa học và Công nghệ). Bản chép theo từng tỉnh: data/raw/00-ca-nuoc/qd-2334-2025-ma-buu-chinh.csv.

    python scripts/importers/postal.py

Dòng nào văn bản ghi sai (mã không đủ 5 chữ số, tên bị lỗi) thì không nạp, in ra để xem.
"""
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import ROOT, UNITS_CSV, POSTAL_CSV, POSTAL_FIELDS, read_csv, write_csv
from vn_text import norm_name

RAW = ROOT / "data" / "raw" / "00-ca-nuoc" / "qd-2334-2025-ma-buu-chinh.csv"
SOURCE_ID = "bkhcn-2334-2025"
PREFIX = re.compile(r"^(X\.|P\.|Đặc khu)\s*")
# Văn bản viết khác danh mục của Cục Thống kê
ALIAS = {"68": {"langbiang - đà lạt": "lang biang - đà lạt", "b' lao": "b'lao"}}


def key(s):
    return norm_name(s).replace("’", "'")


def main():
    units = read_csv(UNITS_CSV)
    by = {}
    for u in units:
        by[(u["province_code"], key(u["unit_name"]))] = u
    rows, skipped = [], []
    for r in read_csv(RAW):
        code, name, pc = r["province_code"], r["doi_tuong_gan_ma"], r["ma_buu_chinh"]
        k = key(PREFIX.sub("", name.strip()))
        k = ALIAS.get(code, {}).get(k, k)
        u = by.get((code, k))
        if not u or not re.fullmatch(r"\d{5}", pc):
            skipped.append(f"tỉnh {code}, dòng {r['stt_trong_tinh']}: '{name}' mã '{pc}'")
            continue
        rows.append({"unit_code": u["unit_code"], "unit_full_name": u["unit_full_name"],
                     "province_code": code, "postal_code": pc, "source_id": SOURCE_ID})
    codes = [r["postal_code"] for r in rows]
    dup = {c for c in codes if codes.count(c) > 1}
    if dup:
        sys.exit(f"Mã bưu chính trùng: {sorted(dup)}")
    rows.sort(key=lambda r: r["unit_code"])
    write_csv(POSTAL_CSV, rows, POSTAL_FIELDS)
    print(f"Ghi {len(rows)} mã vào {POSTAL_CSV.relative_to(ROOT)}")
    for s in skipped:
        print(f"  chưa nạp: {s}")


if __name__ == "__main__":
    main()
