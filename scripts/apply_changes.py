"""Sinh danh mục hiện hành: data/units/provinces.csv và data/units/communes.csv.

Lấy danh mục gốc ngày 1/7/2025 trong data/units/base/, áp lần lượt các thay đổi trong
data/units/changes.csv (theo effective_date) có ngày hiệu lực không muộn hơn hôm nay
(hoặc --as-of YYYY-MM-DD), rồi thêm tên tiếng Anh (phiên âm không dấu, không phải tên
chính thức) và sinh docs/lich-su-thay-doi.md.

    python scripts/apply_changes.py
    python scripts/apply_changes.py --as-of 2026-06-30   # xem danh mục tại một ngày
"""
import sys
import unicodedata
from collections import OrderedDict
from datetime import date

from common import (ROOT, BASE_PROVINCES_CSV, BASE_UNITS_CSV, CHANGES_CSV, PROVINCES_CSV, UNITS_CSV, ISLANDS_CSV, POSTAL_CSV,
                    PROVINCE_FIELDS, UNIT_FIELDS, CHANGE_FIELDS, ISLAND_FIELDS, POSTAL_FIELDS, read_csv, read_header, write_csv, load_ref)

TYPE_EN = {"Xã": "Commune", "Phường": "Ward", "Đặc khu": "Special Zone", "Tỉnh": "Province", "Thành phố": "City"}
EDITABLE = {"tinh": {"province_name", "province_full_name"},
            "xa": {"unit_name", "unit_full_name", "unit_type", "province_code"}}


def ascii_fold(s):
    s = s.replace("Đ", "D").replace("đ", "d")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def province_type(full):
    return "Thành phố" if full.startswith("Thành phố ") else "Tỉnh"


def load_changes(errors):
    if not CHANGES_CSV.exists():
        return []
    if read_header(CHANGES_CSV) != CHANGE_FIELDS:
        errors.append(f"changes.csv: tiêu đề cột phải là {','.join(CHANGE_FIELDS)}")
        return []
    return read_csv(CHANGES_CSV)


def apply(as_of, errors):
    _, _, srcs = load_ref()
    provs = OrderedDict((r["province_code"], dict(r, updated_by="")) for r in read_csv(BASE_PROVINCES_CSV))
    units = OrderedDict((r["unit_code"], dict(r, updated_by="")) for r in read_csv(BASE_UNITS_CSV))
    changes = load_changes(errors)
    applied = []
    for i, c in enumerate(sorted(changes, key=lambda c: (c["effective_date"], c["change_id"])), start=2):
        where = f"changes.csv [{c['change_id']} {c['code']} {c['field']}]"
        if c["level"] not in EDITABLE:
            errors.append(f"{where}: level phải là tinh hoặc xa"); continue
        if c["field"] not in EDITABLE[c["level"]]:
            errors.append(f"{where}: chỉ sửa được {sorted(EDITABLE[c['level']])}"); continue
        if c["source_id"] not in srcs:
            errors.append(f"{where}: source_id '{c['source_id']}' chưa khai báo trong data/sources.csv")
        try:
            eff = date.fromisoformat(c["effective_date"])
        except ValueError:
            errors.append(f"{where}: effective_date không hợp lệ"); continue
        if eff > as_of:
            continue
        table = provs if c["level"] == "tinh" else units
        row = table.get(c["code"])
        if row is None:
            errors.append(f"{where}: không có mã {c['code']}"); continue
        if row[c["field"]] != c["old_value"]:
            errors.append(f"{where}: giá trị cũ là '{row[c['field']]}', không phải '{c['old_value']}'"); continue
        row[c["field"]] = c["new_value"]
        row["source_id"] = c["source_id"]
        row["updated_by"] = c["change_id"]
        applied.append(c)
    for p in provs.values():
        p["province_type"] = province_type(p["province_full_name"])
        p["name_en"] = ascii_fold(p["province_name"])
        p["full_name_en"] = f"{p['name_en']} {TYPE_EN[p['province_type']]}"
    for u in units.values():
        u["name_en"] = ascii_fold(u["unit_name"])
        u["full_name_en"] = f"{u['name_en']} {TYPE_EN[u['unit_type']]}"
        u["is_island"], u["island_source_id"] = "", ""
        u["postal_code"], u["postal_source_id"] = "", ""
    mark_islands(units, srcs, errors)
    mark_postal(units, srcs, errors)
    return provs, units, applied


def mark_islands(units, srcs, errors):
    """Đánh dấu đơn vị cấp xã ở hải đảo theo data/units/islands.csv (mỗi dòng ghi nguồn)."""
    if not ISLANDS_CSV.exists():
        return
    if read_header(ISLANDS_CSV) != ISLAND_FIELDS:
        errors.append(f"islands.csv: tiêu đề cột phải là {','.join(ISLAND_FIELDS)}")
        return
    for r in read_csv(ISLANDS_CSV):
        u = units.get(r["unit_code"])
        where = f"islands.csv [{r['unit_code']}]"
        if u is None:
            errors.append(f"{where}: không có mã này trong danh mục"); continue
        if (u["unit_full_name"], u["province_code"]) != (r["unit_full_name"], r["province_code"]):
            errors.append(f"{where}: danh mục ghi {u['unit_full_name']} ({u['province_code']}), "
                          f"không phải {r['unit_full_name']} ({r['province_code']})"); continue
        if r["source_id"] not in srcs:
            errors.append(f"{where}: source_id '{r['source_id']}' chưa khai báo trong data/sources.csv"); continue
        u["is_island"], u["island_source_id"] = "true", r["source_id"]


def mark_postal(units, srcs, errors):
    """Điền mã bưu chính theo data/units/postal-codes.csv (sinh bởi scripts/import_postal_codes.py)."""
    if not POSTAL_CSV.exists():
        return
    if read_header(POSTAL_CSV) != POSTAL_FIELDS:
        errors.append(f"postal-codes.csv: tiêu đề cột phải là {','.join(POSTAL_FIELDS)}")
        return
    for r in read_csv(POSTAL_CSV):
        u = units.get(r["unit_code"])
        where = f"postal-codes.csv [{r['unit_code']}]"
        if u is None:
            errors.append(f"{where}: không có mã này trong danh mục"); continue
        if (u["unit_full_name"], u["province_code"]) != (r["unit_full_name"], r["province_code"]):
            errors.append(f"{where}: danh mục ghi {u['unit_full_name']} ({u['province_code']}), "
                          f"không phải {r['unit_full_name']} ({r['province_code']})"); continue
        if r["source_id"] not in srcs:
            errors.append(f"{where}: source_id '{r['source_id']}' chưa khai báo trong data/sources.csv"); continue
        u["postal_code"], u["postal_source_id"] = r["postal_code"], r["source_id"]


def changelog(applied, srcs):
    lines = ["# Lịch sử thay đổi đơn vị hành chính", "",
             "Tự sinh từ `data/units/changes.csv` bởi `scripts/apply_changes.py`. Mốc gốc: danh mục 1/7/2025",
             "(Quyết định 19/2025/QĐ-TTg; Phụ lục I kèm Công văn 1027/CTK-CSCL của Cục Thống kê).", ""]
    groups = OrderedDict()
    for c in applied:
        groups.setdefault(c["change_id"], []).append(c)
    for cid, cs in reversed(groups.items()):
        s = srcs.get(cs[0]["source_id"], {})
        lines.append(f"## {cs[0]['effective_date']}: {s.get('doc_number', cs[0]['source_id'])}")
        lines.append("")
        lines.append(f"{s.get('title', '')}")
        lines.append("")
        for c in cs:
            if c["field"] in ("unit_full_name", "province_full_name"):
                lines.append(f"- `{c['code']}` {c['old_value']} → {c['new_value']}")
        lines.append("")
    return "\n".join(lines)


def main(argv):
    as_of = date.today()
    if "--as-of" in argv:
        as_of = date.fromisoformat(argv[argv.index("--as-of") + 1])
    errors = []
    provs, units, applied = apply(as_of, errors)
    if errors:
        print("\n".join(errors))
        sys.exit(f"{len(errors)} lỗi trong changes.csv")
    write_csv(PROVINCES_CSV, provs.values(), PROVINCE_FIELDS)
    write_csv(UNITS_CSV, units.values(), UNIT_FIELDS)
    _, _, srcs = load_ref()
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "lich-su-thay-doi.md").write_text(changelog(applied, srcs) + "\n", encoding="utf-8")
    print(f"Áp {len(applied)} thay đổi (đến {as_of}): {len(provs)} tỉnh, {len(units)} đơn vị cấp xã.")


if __name__ == "__main__":
    main(sys.argv[1:])
