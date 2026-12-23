"""Nạp cơ sở y tế và trường học công lập vào data/offices/<tỉnh>.csv.

Bản chép: data/raw/co-so/co-so-2026.csv, mỗi dòng một cơ sở, cột:
    province_code, office_type, unit_code, ten, dia_chi, dien_thoai, email, trang, ghi_chu, nguon

- office_type: benh_vien, trung_tam_y_te, truong_thpt (cấp tỉnh, để trống unit_code);
  tram_y_te, truong_hoc (cấp xã, unit_code là mã xã quản lý cơ sở).
- dia_chi chép nguyên văn từ trang của chính cơ sở (chân trang, trang liên hệ) hoặc văn bản
  nhà nước. Không chép từ Google Maps hay đoạn trích của công cụ tìm kiếm.
- trang: trang web của cơ sở (tên miền, không có https://), để trống nếu không có.
- nguon: source_id khi địa chỉ lấy từ một văn bản riêng. Để trống thì nguồn là bản chép theo
  tỉnh: co-so-yte-<mã tỉnh>-2026 (y tế) hoặc co-so-gd-<mã tỉnh>-2026 (giáo dục), url trỏ tới trang
  danh sách đơn vị trực thuộc của Sở; notes ghi rằng địa chỉ chép từ trang của từng cơ sở.

office_id = <mã tỉnh hoặc mã xã>-<loại>-<số thứ tự theo thứ tự trong bản chép>. Chỉ thêm dòng mới
vào cuối bản chép để số thứ tự không đổi.

Chỉ nạp địa chỉ theo địa giới sau 1/7/2025 (xem CLAUDE.md); dòng bị bỏ được in ra.

    python scripts/import_co_so.py
"""
import re
from collections import defaultdict
from pathlib import Path
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, OFFICE_TYPES, read_csv, replace_source_rows, load_ref
from import_office_table import clean, phone_ok
from import_thue import SEP_RE, new_address_problem
from new_province import slug
from vn_text import norm_name

SRC = ROOT / "data" / "raw" / "co-so" / "co-so-2026.csv"
CHECKED = "2026-12-23"
GROUP = {"benh_vien": "yte", "trung_tam_y_te": "yte", "tram_y_te": "yte", "truong_thpt": "gd", "truong_hoc": "gd"}


def source_of(r):
    return r["nguon"] or f"co-so-{GROUP[r['office_type']]}-{r['province_code']}-2026"


def main():
    provinces, units, _ = load_ref()
    names = defaultdict(set)
    for u in units.values():
        names[u["province_code"]].add(norm_name(u["unit_name"]))
    cities = {norm_name(p["province_name"]) for p in provinces.values() if p["province_type"] == "Thành phố"}
    raw = read_csv(SRC)
    own = {source_of(r) for r in raw}
    taken = set()
    for p in Path(OFFICES_DIR).glob("*.csv"):
        taken |= {r["office_id"] for r in read_csv(p) if r["source_id"] not in own}
    rows, skipped, seq = defaultdict(list), [], defaultdict(int)
    for r in raw:
        code, otype, src = r["province_code"], r["office_type"], source_of(r)
        rows[(code, src)]
        if otype not in GROUP:
            skipped.append(f"{code} {r['ten']}: office_type '{otype}' không thuộc bản chép này")
            continue
        level = "xa" if "xa" in OFFICE_TYPES[otype][1] else "tinh"
        unit = units.get(r["unit_code"], {}) if level == "xa" else {}
        if level == "xa" and (not unit or unit["province_code"] != code):
            skipped.append(f"{code} {r['ten']}: unit_code '{r['unit_code']}' không có trong danh mục của tỉnh")
            continue
        owner = r["unit_code"] if level == "xa" else code
        seq[(owner, otype)] += 1
        oid = f"{owner}-{otype}-{seq[(owner, otype)]}"
        if oid in taken:
            skipped.append(f"{code} {r['ten']}: đã có {oid} từ nguồn khác")
            continue
        addr_raw = r["dia_chi"].replace("\u200d", "")
        why = new_address_problem(addr_raw, names[code], cities)
        if why:
            skipped.append(f"{code} {r['ten']} ({src}): {why}: {addr_raw}")
            continue
        notes = [r["ghi_chu"]] if r["ghi_chu"] else []
        phone = re.split(r"\s*[;,]\s*|\s+-\s+|\s+hoặc\s+", r["dien_thoai"])[0].strip()
        if phone and not phone_ok(phone):
            notes.append("Số điện thoại trên trang viết theo mẫu cũ hoặc sai mẫu, chưa ghi")
            phone = ""
        rows[(code, src)].append({f: "" for f in OFFICE_FIELDS} | {
            "office_id": oid, "level": level, "province_code": code, "unit_code": unit.get("unit_code", ""),
            "unit_name": unit.get("unit_name", ""), "office_type": otype, "name": r["ten"],
            "address": clean(SEP_RE.sub(", ", addr_raw), provinces[code]["province_name"]),
            "phone": phone, "email": r["email"], "website": f"https://{r['trang']}" if r["trang"] else "",
            "source_id": src, "checked_date": CHECKED, "verification": "transcribed",
            "notes": "; ".join(notes)})
    total = 0
    for (code, src), rs in sorted(rows.items()):
        out = OFFICES_DIR / f"{code}-{slug(provinces[code]['province_name'])}.csv"
        if rs or out.exists():
            replace_source_rows(out, src, rs, OFFICE_FIELDS)
        total += len(rs)
    print(f"Nạp {total} cơ sở y tế, giáo dục; chưa nạp {len(skipped)} dòng:")
    for s in skipped:
        print("  " + s)


if __name__ == "__main__":
    main()
