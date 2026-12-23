"""Đối chiếu số dòng với tổng công bố, không suy ra độ chính xác của tên."""
from collections import Counter
from common import DATA, VILLAGES_CSV, VILLAGE_PROVINCE_CSV, load_ref, read_csv, write_csv


def audit():
    provinces, _, sources = load_ref()
    refs = {r["province_code"]: r for r in read_csv(VILLAGE_PROVINCE_CSV)}
    totals, provisional = Counter(), Counter()
    for row in read_csv(VILLAGES_CSV):
        code = row["province_code"]
        totals[code] += 1
        if sources[row["source_id"]]["kind"] == "compiled_list":
            provisional[code] += 1
    for code in sorted(provinces):
        ref = refs.get(code, {})
        count = ref.get("count_after", "")
        yield dict(province_code=code, rows=totals[code], compiled_list=provisional[code],
                   reference_count=count, difference=totals[code]-int(count) if count else "",
                   status=ref.get("status", ""), as_of=ref.get("as_of", ""),
                   source_id=ref.get("source_id", ""))


if __name__ == "__main__":
    rows = list(audit())
    write_csv(DATA / "villages/audit.csv", rows, list(rows[0]))
