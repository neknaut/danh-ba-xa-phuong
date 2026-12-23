"""Chuyển bản chép danh sách trụ sở chính 168 Công an cấp xã của Công an TP Hồ Chí Minh
sang data/offices/79-ho-chi-minh.csv.

Bản chép: data/raw/79-ho-chi-minh/ca-tphcm-tru-so-2025.csv, chép tay từ ảnh "Danh sách trụ sở
chính của 167 Công an cấp xã, 01 đặc khu và 10 đồn công an trên địa bàn Thành phố Hồ Chí Minh"
do Báo Sài Gòn Giải Phóng đăng ngày 1/7/2025 (Công an TP công bố tối 30/6/2025). Chỉ chép
STT 1-168 (công an phường, xã, đặc khu); 10 đồn công an không gắn với một xã nên chưa chép.

    python scripts/import_hcm_ca_2025.py
"""
import re
import sys
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from vn_text import norm_name

SRC = ROOT / "data" / "raw" / "79-ho-chi-minh" / "ca-tphcm-tru-so-2025.csv"
OUT = OFFICES_DIR / "79-ho-chi-minh.csv"
SOURCE_ID, CHECKED = "hcm-ca-168-2025", "2026-12-23"
NAME_RE = re.compile(r"^(?:Công an (Phường|Xã)|(Đặc khu)) (.+)$")
TAIL_RE = re.compile(r",\s*Thành phố Hồ Chí(?: Minh)?\s*$")


def main():
    _, units, _ = load_ref()
    by_name = {norm_name(u["unit_name"]): u for u in units.values() if u["province_code"] == "79"}
    out, problems = [], []
    for r in read_csv(SRC):
        m = NAME_RE.match(r["ten_cong_an"].strip())
        if not m:
            problems.append(f"STT {r['stt']}: không đọc được tên '{r['ten_cong_an']}'")
            continue
        kind = (m.group(1) or m.group(2)).lower()
        u = by_name.get(norm_name(m.group(3)))
        if not u:
            problems.append(f"STT {r['stt']}: không khớp '{r['ten_cong_an']}'")
            continue
        if kind != u["unit_type"].lower():
            problems.append(f"STT {r['stt']}: văn bản ghi {kind} nhưng danh mục là {u['unit_type']}")
        out.append({f: "" for f in OFFICE_FIELDS} | {
            "office_id": f"{u['unit_code']}-cong_an-1", "level": "xa", "province_code": "79",
            "unit_code": u["unit_code"], "unit_name": u["unit_name"], "office_type": "cong_an",
            "name": f"Công an {u['unit_type'].lower()} {u['unit_name']}",
            "address": TAIL_RE.sub("", r["tru_so_chinh"]).strip(),
            "source_id": SOURCE_ID, "checked_date": CHECKED, "verification": "transcribed",
        })
    if problems:
        sys.exit("\n".join(problems))
    codes = [r["unit_code"] for r in out]
    if len(set(codes)) != len(codes):
        sys.exit("Có xã bị lặp.")
    replace_source_rows(OUT, SOURCE_ID, out, OFFICE_FIELDS)
    print(f"Đã ghi {len(out)} trụ sở công an vào {OUT.relative_to(ROOT)}; "
          f"còn {len(by_name) - len(out)} đơn vị của TP chưa có trong danh sách")


if __name__ == "__main__":
    main()
