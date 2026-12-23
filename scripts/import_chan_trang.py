"""Nạp địa chỉ cơ quan cấp tỉnh chép từ chân trang trang thông tin điện tử chính thức của cơ quan đó.

Hai bản chép, mỗi dòng một trang (cột trang là tên miền):
- data/raw/chan-trang/chan-trang-2026.csv: cơ quan cấp tỉnh (Công an tỉnh, UBND tỉnh).
  source_id = tên miền bỏ ".gov.vn", dấu chấm thành gạch ngang, thêm "-2026" (ví dụ congan-caobang-2026);
  office_id = <mã tỉnh>-<loại>-1.
- data/raw/trang-xa/trang-xa-2026.csv: UBND xã, phường, đặc khu, chép từ chân trang trang thông tin điện tử
  của chính xã đó (chân trang nêu tên xã và địa chỉ có tên xã). source_id = trang-xa-<mã tỉnh>-2026;
  office_id = <mã xã>-ubnd-1. Chỉ chép số máy bàn (02...) và thư điện tử .gov.vn, không chép số di động
  hay hộp thư cá nhân.
Cơ quan đã có từ nguồn khác thì không nạp đè.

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
XA_SRC = ROOT / "data" / "raw" / "trang-xa" / "trang-xa-2026.csv"
CHECKED = "2026-12-23"


def source_id(trang):
    return trang.removesuffix(".gov.vn").replace(".", "-") + "-2026"


def existing_ids(src_ids):
    """office_id đã có từ nguồn khác (không phải các nguồn của bản chép này)."""
    ids = set()
    for p in Path(OFFICES_DIR).glob("*.csv"):
        ids |= {r["office_id"] for r in read_csv(p) if r["source_id"] not in src_ids}
    return ids


def office(oid, level, code, unit, otype, name, addr, phone, email, site, src, notes):
    if phone and not phone_ok(phone):
        notes.append("Số điện thoại trên trang viết theo mẫu cũ hoặc sai mẫu, chưa ghi")
        phone = ""
    return {f: "" for f in OFFICE_FIELDS} | {
        "office_id": oid, "level": level, "province_code": code, "unit_code": unit.get("unit_code", ""),
        "unit_name": unit.get("unit_name", ""), "office_type": otype, "name": name, "address": addr,
        "phone": phone, "email": email, "website": f"https://{site}", "source_id": src,
        "checked_date": CHECKED, "verification": "transcribed", "notes": "; ".join(notes)}


def main():
    provinces, units, _ = load_ref()
    names = defaultdict(set)
    for u in units.values():
        names[u["province_code"]].add(norm_name(u["unit_name"]))
    cities = {norm_name(p["province_name"]) for p in provinces.values() if p["province_type"] == "Thành phố"}
    raw, raw_xa = read_csv(SRC), read_csv(XA_SRC)
    taken = existing_ids({source_id(r["trang"]) for r in raw} | {f"trang-xa-{r['province_code']}-2026" for r in raw_xa})
    rows, skipped = defaultdict(list), []

    def check(code, oid, label, src, addr_raw):
        rows[(code, src)]
        if oid in taken:
            skipped.append(f"{code} {label} ({src}): đã có {oid} từ nguồn khác")
            return None
        why = new_address_problem(addr_raw, names[code], cities)
        if why:
            skipped.append(f"{code} {label} ({src}): {why}: {addr_raw}")
            return None
        return clean(SEP_RE.sub(", ", addr_raw), provinces[code]["province_name"])

    for r in raw:
        code, src = r["province_code"], source_id(r["trang"])
        oid = f"{code}-{r['office_type']}-1"
        addr = check(code, oid, r["ten"], src, r["dia_chi"])
        if addr:
            phone = re.split(r"\s*[;,]\s*|\s+-\s+|\s+hoặc\s+", r["dien_thoai"])[0].strip()
            notes = [r["ghi_chu"]] if r["ghi_chu"] else []
            rows[(code, src)].append(office(oid, "tinh", code, {}, r["office_type"], r["ten"], addr, phone,
                                            r["email"], r["trang"], src, notes))
    for r in raw_xa:
        code, src, u = r["province_code"], f"trang-xa-{r['province_code']}-2026", units[r["unit_code"]]
        oid = f"{r['unit_code']}-ubnd-1"
        addr = check(code, oid, r["ten_don_vi"], src, r["dia_chi"])
        if addr:
            notes = []
            if norm_name(addr.split(",")[0]) == norm_name(u["unit_name"]):
                notes.append("Chân trang chỉ ghi tên xã, chưa có số nhà, thôn")
            phone = re.split(r"\s*[;,]\s*|\s+-\s+", r["dien_thoai"])[0].strip()
            rows[(code, src)].append(office(oid, "xa", code, u, "ubnd", "", addr, phone, r["email"],
                                            r["trang"], src, notes))
    total = 0
    for (code, src), rs in sorted(rows.items()):
        out = OFFICES_DIR / f"{code}-{slug(provinces[code]['province_name'])}.csv"
        if rs or out.exists():
            replace_source_rows(out, src, rs, OFFICE_FIELDS)
        total += len(rs)
    print(f"Nạp {total} cơ quan từ chân trang trang chính thức; chưa nạp {len(skipped)} dòng:")
    for s in skipped:
        print("  " + s)


if __name__ == "__main__":
    main()
