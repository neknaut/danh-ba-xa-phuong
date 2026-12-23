"""Nạp địa chỉ cơ quan cấp tỉnh chép từ chân trang trang thông tin điện tử chính thức của cơ quan đó.

Bản chép: data/raw/chan-trang/chan-trang-2026.csv, mỗi dòng một trang (cột trang là tên miền).
source_id = tên miền bỏ ".gov.vn", dấu chấm thành gạch ngang, thêm "-2026" (ví dụ congan-caobang-2026).
office_id = <mã tỉnh>-<loại>-1. Tỉnh đã có cơ quan cùng loại từ nguồn khác thì không nạp đè.

Chỉ nạp địa chỉ theo địa giới sau 1/7/2025 (xem CLAUDE.md); dòng bị bỏ được in ra.

    python scripts/import_chan_trang.py
"""
import re
from collections import defaultdict
from pathlib import Path
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from import_office_table import clean, phone_ok
from import_thue import SEP_RE, new_address_problem
from new_province import slug
from vn_text import norm_name

SRC = ROOT / "data" / "raw" / "chan-trang" / "chan-trang-2026.csv"
CHECKED = "2026-12-23"


def source_id(trang):
    return trang.removesuffix(".gov.vn").replace(".", "-") + "-2026"


def existing_ids(src_ids):
    """office_id đã có từ nguồn khác (không phải các nguồn của bản chép này)."""
    ids = set()
    for p in Path(OFFICES_DIR).glob("*.csv"):
        ids |= {r["office_id"] for r in read_csv(p) if r["source_id"] not in src_ids}
    return ids


def main():
    provinces, units, _ = load_ref()
    names = defaultdict(set)
    for u in units.values():
        names[u["province_code"]].add(norm_name(u["unit_name"]))
    cities = {norm_name(p["province_name"]) for p in provinces.values() if p["province_type"] == "Thành phố"}
    raw = read_csv(SRC)
    taken = existing_ids({source_id(r["trang"]) for r in raw})
    rows, skipped = defaultdict(list), []
    for r in raw:
        code, src = r["province_code"], source_id(r["trang"])
        prov = provinces[code]
        rows[(code, src)]
        oid = f"{code}-{r['office_type']}-1"
        if oid in taken:
            skipped.append(f"{code} {r['ten']} ({src}): đã có {oid} từ nguồn khác")
            continue
        why = new_address_problem(r["dia_chi"], names[code], cities)
        if why:
            skipped.append(f"{code} {r['ten']} ({src}): {why}: {r['dia_chi']}")
            continue
        addr = clean(SEP_RE.sub(", ", r["dia_chi"]), prov["province_name"])
        notes = [r["ghi_chu"]] if r["ghi_chu"] else []
        phone = re.split(r"\s*[;,]\s*|\s+-\s+", r["dien_thoai"])[0].strip()
        if phone and not phone_ok(phone):
            notes.append("Số điện thoại trên trang viết theo mẫu cũ hoặc sai mẫu, chưa ghi")
            phone = ""
        rows[(code, src)].append({f: "" for f in OFFICE_FIELDS} | {
            "office_id": oid, "level": "tinh", "province_code": code, "office_type": r["office_type"],
            "name": r["ten"], "address": addr, "phone": phone, "email": r["email"],
            "website": f"https://{r['trang']}", "source_id": src, "checked_date": CHECKED,
            "verification": "transcribed", "notes": "; ".join(notes)})
    total = 0
    for (code, src), rs in sorted(rows.items()):
        out = OFFICES_DIR / f"{code}-{slug(provinces[code]['province_name'])}.csv"
        if rs or out.exists():
            replace_source_rows(out, src, rs, OFFICE_FIELDS)
        total += len(rs)
    print(f"Nạp {total} cơ quan từ chân trang; chưa nạp {len(skipped)} dòng:")
    for s in skipped:
        print("  " + s)


if __name__ == "__main__":
    main()
