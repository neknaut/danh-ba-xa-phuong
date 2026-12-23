"""Chuyển bản chép danh sách trụ sở 126 Công an cấp xã của Công an TP Hà Nội sang data/offices/01-ha-noi.csv.

Bản chép: data/raw/01-ha-noi/ca-tp-ha-noi-126-tru-so-2025.csv, chép tay từ 8 ảnh phụ lục
"Danh sách trụ sở chính và trụ sở tiếp nhận thủ tục hành chính tạm thời của 126 Công an cấp xã"
do Báo Đại biểu Nhân dân đăng ngày 2/7/2025. Chỉ chép cột "Trụ sở chính"; các điểm tiếp nhận
tạm thời không chép vì văn bản ghi là tạm thời. Ô "địa chỉ cũ" không chép.

    python scripts/import_hanoi_ca_2025.py
"""
import sys
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from vn_text import norm_name

SRC = ROOT / "data" / "raw" / "01-ha-noi" / "ca-tp-ha-noi-126-tru-so-2025.csv"
OUT = OFFICES_DIR / "01-ha-noi.csv"
SOURCE_ID, CHECKED = "hn-ca-126-2025", "2026-12-23"
PREFIX = {"CAP": "phường", "CAX": "xã"}


def main():
    _, units, _ = load_ref()
    by_name = {norm_name(u["unit_name"]): u for u in units.values() if u["province_code"] == "01"}
    out, problems = [], []
    for r in read_csv(SRC):
        kind, _, name = r["ten_cong_an"].partition(" ")
        u = by_name.get(norm_name(name))
        if kind not in PREFIX or not u:
            problems.append(f"STT {r['stt']}: không khớp '{r['ten_cong_an']}'")
            continue
        if PREFIX[kind] != u["unit_type"].lower():
            problems.append(f"STT {r['stt']}: văn bản ghi {kind} nhưng danh mục là {u['unit_type']}")
        address = r["tru_so_chinh"].strip()
        only_name = norm_name(address) == norm_name(u["unit_name"])
        out.append({f: "" for f in OFFICE_FIELDS} | {
            "office_id": f"{u['unit_code']}-cong_an-1", "level": "xa", "province_code": "01",
            "unit_code": u["unit_code"], "unit_name": u["unit_name"], "office_type": "cong_an",
            "name": f"Công an {u['unit_type'].lower()} {u['unit_name']}",
            "address": address, "source_id": SOURCE_ID, "checked_date": CHECKED,
            "verification": "transcribed",
            "notes": "Văn bản chỉ ghi tên xã, chưa có số nhà, thôn" if only_name else "",
        })
    if problems:
        sys.exit("\n".join(problems))
    if len({r["unit_code"] for r in out}) != len(out):
        sys.exit("Có xã bị lặp.")
    replace_source_rows(OUT, SOURCE_ID, out, OFFICE_FIELDS)
    print(f"Đã ghi {len(out)} trụ sở công an vào {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
