"""Tạo file mẫu để nhập dữ liệu một tỉnh.

    python scripts/new_province.py 40                    # mọi loại cơ quan cấp xã + cấp tỉnh
    python scripts/new_province.py 40 hcc tram_y_te      # chỉ một số loại

Ghi ra templates/<mã>-<tên>.csv: mỗi xã một dòng cho từng loại cơ quan cấp xã, và một
dòng cho từng loại cơ quan cấp tỉnh. Điền theo nguồn, xoá dòng không có dữ liệu, rồi
chuyển sang data/offices/. Ô nào nguồn không ghi thì để trống.
"""
import sys
import unicodedata
from common import ROOT, OFFICE_FIELDS, OFFICE_TYPES, write_csv, load_ref


def slug(s):
    s = unicodedata.normalize("NFD", s.replace("Đ", "D").replace("đ", "d"))
    return "-".join("".join(c for c in s if unicodedata.category(c) != "Mn").lower().split())


def main(code, types):
    prov, units, _ = load_ref()
    if code not in prov:
        sys.exit(f"Không có tỉnh mã {code} trong data/reference/provinces.csv")
    blank = {f: "" for f in OFFICE_FIELDS}
    rows = []
    for t in types:
        if "tinh" in OFFICE_TYPES[t][1]:
            rows.append({**blank, "office_id": f"{code}-{t}-1", "level": "tinh", "province_code": code,
                         "office_type": t, "verification": "transcribed"})
    for uc, u in sorted(units.items()):
        if u["province_code"] != code:
            continue
        for t in types:
            if "xa" in OFFICE_TYPES[t][1]:
                rows.append({**blank, "office_id": f"{uc}-{t}-1", "level": "xa", "province_code": code,
                             "unit_code": uc, "unit_name": u["unit_name"], "office_type": t,
                             "verification": "transcribed"})
    out = ROOT / "templates" / f"{code}-{slug(prov[code]['province_name'])}.csv"
    write_csv(out, rows, OFFICE_FIELDS)
    print(f"Đã tạo {out.relative_to(ROOT)} ({len(rows)} dòng)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    t = sys.argv[2:] or list(OFFICE_TYPES)
    bad = [x for x in t if x not in OFFICE_TYPES]
    if bad:
        sys.exit(f"Loại không hợp lệ: {bad}. Chọn trong {list(OFFICE_TYPES)}")
    main(sys.argv[1], t)
