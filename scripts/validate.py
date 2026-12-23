"""Kiểm tra data/sources.csv, data/units/village-counts.csv và mọi file data/offices/*.csv. Thoát với mã 1 nếu có lỗi.

    python scripts/validate.py
"""
import sys
from common import load_ref, read_csv, VILLAGE_COUNTS_CSV, VILLAGE_COUNT_FIELDS
from offices import check_sources, read_rows, check_row, merge


def check_village_counts(units, srcs, errors):
    """Mỗi dòng: mã xã có trong danh mục, đúng tên và tỉnh, số nguyên, nguồn đã khai báo."""
    if not VILLAGE_COUNTS_CSV.exists():
        return
    rows = read_csv(VILLAGE_COUNTS_CSV)
    if rows and list(rows[0]) != VILLAGE_COUNT_FIELDS:
        errors.append(f"village-counts.csv: tiêu đề cột phải là {','.join(VILLAGE_COUNT_FIELDS)}")
        return
    seen = set()
    for r in rows:
        where = f"village-counts.csv [{r['unit_code']}]"
        u = units.get(r["unit_code"])
        if u is None:
            errors.append(f"{where}: không có mã này trong danh mục"); continue
        if (u["unit_full_name"], u["province_code"]) != (r["unit_full_name"], r["province_code"]):
            errors.append(f"{where}: danh mục ghi {u['unit_full_name']} ({u['province_code']})")
        if r["unit_code"] in seen:
            errors.append(f"{where}: trùng dòng")
        seen.add(r["unit_code"])
        for f in ("count_before", "count_after"):
            if r[f] and not r[f].isdigit():
                errors.append(f"{where}: {f} phải là số nguyên")
        if not r["count_after"]:
            errors.append(f"{where}: thiếu count_after")
        if r["source_id"] not in srcs:
            errors.append(f"{where}: source_id '{r['source_id']}' chưa khai báo trong data/sources.csv")


def run():
    errors = []
    prov, units, srcs = load_ref()
    check_sources(srcs, errors)
    check_village_counts(units, srcs, errors)
    rows = read_rows(errors)
    for fname, line, r in rows:
        check_row(fname, line, r, prov, units, srcs, errors)
    merge(rows, errors)
    return rows, errors


def main():
    rows, errors = run()
    for e in errors:
        print(e)
    print(f"Đã kiểm tra {len(rows)} dòng cơ quan, {len(errors)} lỗi.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
