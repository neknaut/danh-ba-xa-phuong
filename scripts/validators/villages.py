"""Kiểm tra danh mục thôn và các tổng tham chiếu."""
from common import (read_csv, VILLAGE_COUNTS_CSV, VILLAGE_COUNT_FIELDS, VILLAGE_PROVINCE_CSV,
                    VILLAGE_PROVINCE_FIELDS, VILLAGE_STATUS, VILLAGES_CSV, VILLAGE_FIELDS, VILLAGE_TYPES)
from offices import _date_ok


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
    rows = read_csv(VILLAGES_CSV) if VILLAGES_CSV.exists() else []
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
    for code, want in counts.items():
        n = per_unit.get(code, 0)
        if want and want.isdigit() and int(want) != n:
            errors.append(f"villages.csv [{code}]: có {n} dòng nhưng village-counts.csv ghi {want}")


def check_village_provinces(prov, units, srcs, errors):
    """Tổng theo tỉnh; nếu có đủ số từng xã của tỉnh thì tổng các xã phải bằng tổng tỉnh."""
    if not VILLAGE_PROVINCE_CSV.exists():
        return
    rows = read_csv(VILLAGE_PROVINCE_CSV)
    if rows and list(rows[0]) != VILLAGE_PROVINCE_FIELDS:
        errors.append(f"village-counts-provinces.csv: tiêu đề cột phải là {','.join(VILLAGE_PROVINCE_FIELDS)}")
        return
    expected = {}
    for code, unit in units.items():
        expected.setdefault(unit["province_code"], set()).add(code)
    by_prov = {}
    if VILLAGE_COUNTS_CSV.exists():
        for r in read_csv(VILLAGE_COUNTS_CSV):
            if r["count_after"].isdigit():
                by_prov.setdefault(r["province_code"], {})[r["unit_code"]] = int(r["count_after"])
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
        pc = r["province_code"]
        counts = by_prov.get(pc, {})
        if not counts or not r["count_after"].isdigit():
            continue
        total, target = sum(counts.values()), int(r["count_after"])
        if counts.keys() == expected.get(pc) and total != target:
            errors.append(f"{where}: tổng các xã ({total}) khác tổng tỉnh ({target})")
        elif r["status"] == "done" and total > target:
            errors.append(f"{where}: tổng các xã đã có số liệu ({total}) vượt tổng tỉnh ({target})")
