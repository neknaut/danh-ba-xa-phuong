"""Nạp địa chỉ Thuế tỉnh, thành phố (cơ quan thuế cấp tỉnh từ 1/7/2025) vào data/offices/.

Bản chép: data/raw/thue/thue-tinh-2026.csv, chép từ chân trang (phần "Địa chỉ", "Điện thoại")
của trang thông tin điện tử từng Thuế tỉnh, thành phố thuộc Cục Thuế, địa chỉ
https://<trang>.gdt.gov.vn/wps/portal. Mỗi trang là một nguồn riêng, source_id "gdt-<trang>-2026".
Trang nào chân trang không ghi địa chỉ thì chưa có dòng.

Số Thuế tỉnh, thành phố (34) và số Thuế cơ sở (350) theo Quyết định 1376/QĐ-CT ngày 30/6/2025
của Cục Thuế. Địa chỉ Thuế cơ sở chưa thấy cơ quan nhà nước công bố bản cập nhật nên chưa nạp.

    python scripts/import_thue_tinh.py
"""
import re
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from import_office_table import clean, phone_ok
from new_province import slug

SRC = ROOT / "data" / "raw" / "thue" / "thue-tinh-2026.csv"
CHECKED = "2026-12-23"
# Trang nào dùng gạch ngang để ngăn các phần địa chỉ thì đổi thành dấu phẩy (giữ gạch trong "CC - 02")
SEP_RE = re.compile(r"\s[–-]\s(?=(?:[Pp]hường|[Tt]ỉnh|[Đđ]ường|[Đđ]ại lộ|TP)\b)")


def main():
    provinces, _, _ = load_ref()
    for r in read_csv(SRC):
        code = r["province_code"]
        prov = provinces[code]
        addr = clean(SEP_RE.sub(", ", r["dia_chi"]), prov["province_name"])
        notes = [r["ghi_chu"]] if r["ghi_chu"] else []
        phone = r["dien_thoai"].strip()
        if phone and not phone_ok(phone):
            notes.append("Số điện thoại trên trang viết theo mẫu cũ hoặc sai mẫu, chưa ghi")
            phone = ""
        full = prov["province_full_name"]
        row = {f: "" for f in OFFICE_FIELDS} | {
            "office_id": f"{code}-thue-1", "level": "tinh", "province_code": code, "office_type": "thue",
            "name": f"Thuế {full[0].lower() + full[1:]}", "address": addr, "phone": phone,
            "website": f"https://{r['trang']}.gdt.gov.vn", "source_id": f"gdt-{r['trang']}-2026",
            "checked_date": CHECKED, "verification": "transcribed", "notes": "; ".join(notes)}
        out = OFFICES_DIR / f"{code}-{slug(prov['province_name'])}.csv"
        replace_source_rows(out, row["source_id"], [row], OFFICE_FIELDS)
        print(f"{code} {prov['province_name']}: {addr}")


if __name__ == "__main__":
    main()
