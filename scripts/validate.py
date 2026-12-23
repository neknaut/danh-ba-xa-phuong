"""Kiểm tra data/sources.csv, data/units/village-counts.csv, villages.csv và mọi file data/offices/*.csv. Thoát với mã 1 nếu có lỗi.

    python scripts/validate.py
"""
import sys
from common import (load_ref, read_csv, VILLAGE_COUNTS_CSV, VILLAGE_COUNT_FIELDS, VILLAGE_PROVINCE_CSV,
                    VILLAGE_PROVINCE_FIELDS, VILLAGE_STATUS, VILLAGES_CSV, VILLAGE_FIELDS, VILLAGE_TYPES)
from offices import _date_ok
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


def check_villages(units, srcs, errors):
    """Tên từng thôn, tổ dân phố: mã xã đúng danh mục, loại hợp lệ, không trùng tên trong xã,
    và nếu xã có trong village-counts.csv thì số dòng phải bằng count_after."""
    if not VILLAGES_CSV.exists():
        return
    rows = read_csv(VILLAGES_CSV)
    if rows and list(rows[0]) != VILLAGE_FIELDS:
        errors.append(f"villages.csv: tiêu đề cột phải là {','.join(VILLAGE_FIELDS)}")
        return
    counts = {r["unit_code"]: r["count_after"] for r in read_csv(VILLAGE_COUNTS_CSV)} if VILLAGE_COUNTS_CSV.exists() else {}
    seen, per_unit = set(), {}
    for r in rows:
        where = f"villages.csv [{r['unit_code']} {r['village_name']}]"
        u = units.get(r["unit_code"])
        if u is None:
            errors.append(f"{where}: không có mã xã này trong danh mục"); continue
        if (u["unit_full_name"], u["province_code"]) != (r["unit_full_name"], r["province_code"]):
            errors.append(f"{where}: danh mục ghi {u['unit_full_name']} ({u['province_code']})")
        if r["village_type"] not in VILLAGE_TYPES:
            errors.append(f"{where}: village_type phải thuộc {sorted(VILLAGE_TYPES)}")
        if not r["village_name"].strip():
            errors.append(f"{where}: thiếu village_name")
        key = (r["unit_code"], r["village_type"], r["village_name"])
        if key in seen:
            errors.append(f"{where}: trùng dòng")
        seen.add(key)
        if r["source_id"] not in srcs:
            errors.append(f"{where}: source_id '{r['source_id']}' chưa khai báo trong data/sources.csv")
        per_unit[r["unit_code"]] = per_unit.get(r["unit_code"], 0) + 1
    for code, n in per_unit.items():
        want = counts.get(code)
        if want and want.isdigit() and int(want) != n:
            errors.append(f"villages.csv [{code}]: có {n} dòng nhưng village-counts.csv ghi {want}")


def check_village_provinces(prov, srcs, errors):
    """Tổng theo tỉnh; nếu có đủ số từng xã của tỉnh thì tổng các xã phải bằng tổng tỉnh."""
    if not VILLAGE_PROVINCE_CSV.exists():
        return
    rows = read_csv(VILLAGE_PROVINCE_CSV)
    if rows and list(rows[0]) != VILLAGE_PROVINCE_FIELDS:
        errors.append(f"village-counts-provinces.csv: tiêu đề cột phải là {','.join(VILLAGE_PROVINCE_FIELDS)}")
        return
    by_prov = {}
    if VILLAGE_COUNTS_CSV.exists():
        for r in read_csv(VILLAGE_COUNTS_CSV):
            by_prov.setdefault(r["province_code"], []).append(int(r["count_after"] or 0))
    for r in rows:
        where = f"village-counts-provinces.csv [{r['province_code']}]"
        p = prov.get(r["province_code"])
        if p is None:
            errors.append(f"{where}: không có mã tỉnh này"); continue
        if p["province_full_name"] != r["province_full_name"]:
            errors.append(f"{where}: danh mục ghi {p['province_full_name']}")
        for f in ("count_before", "count_after"):
            if r[f] and not r[f].isdigit():
                errors.append(f"{where}: {f} phải là số nguyên")
        if r["status"] not in VILLAGE_STATUS:
            errors.append(f"{where}: status phải thuộc {sorted(VILLAGE_STATUS)}")
        if not _date_ok(r["as_of"]):
            errors.append(f"{where}: as_of không hợp lệ")
        if r["source_id"] not in srcs:
            errors.append(f"{where}: source_id '{r['source_id']}' chưa khai báo trong data/sources.csv")
        xs = by_prov.get(r["province_code"])
        if xs and r["count_after"].isdigit() and sum(xs) != int(r["count_after"]):
            errors.append(f"{where}: tổng các xã ({sum(xs)}) khác tổng tỉnh ({r['count_after']})")


def run():
    errors = []
    prov, units, srcs = load_ref()
    check_sources(srcs, errors)
    check_village_counts(units, srcs, errors)
    check_village_provinces(prov, srcs, errors)
    check_villages(units, srcs, errors)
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
