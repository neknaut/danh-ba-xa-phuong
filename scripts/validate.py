"""Kiểm tra data/sources.csv, data/units/village-counts.csv, villages.csv và mọi file data/offices/*.csv. Thoát với mã 1 nếu có lỗi.

    python scripts/validate.py
"""
import sys
from common import load_ref
from offices import check_sources, read_rows, check_row, merge
from validators.villages import check_village_counts, check_villages, check_village_provinces


def run():
    errors = []
    prov, units, srcs = load_ref()
    check_sources(srcs, errors)
    check_village_counts(units, srcs, errors)
    check_village_provinces(prov, units, srcs, errors)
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
