"""Mốc 01/07/2025 theo Điều 1 Nghị quyết 202/2025/QH15."""
from collections import Counter
from decimal import Decimal
from common import read_csv


def snapshot(data, provinces, sources):
    stats = read_csv(data / "demographics/provinces-2025-07-01.csv")
    mapping = read_csv(data / "address_mapping/provinces-2025-07-01.csv")
    for row in stats + mapping:
        if row["source_id"] not in sources or row["province_code"] not in provinces:
            raise ValueError(f"Sai nguồn hoặc mã tỉnh: {row}")
        row["article_1_clause"] = int(row["article_1_clause"])
    clauses = {}
    for row in stats:
        area = Decimal(row["official_area_km2"])
        row["population"] = int(row["population"])
        if not area.is_finite() or area <= 0 or row["population"] <= 0:
            raise ValueError(f"Sai diện tích hoặc dân số: {row}")
        row["official_area_km2"] = float(area)
        clauses[row["province_code"]] = row["article_1_clause"]
    if len(stats) != 23 or set(clauses.values()) != set(range(1, 24)):
        raise ValueError("Thiếu hoặc trùng tỉnh tại khoản 1–23")
    names = {r["old_province_name"].strip().casefold() for r in mapping}
    if len(mapping) != 63 or len(names) != 63 or "" in names:
        raise ValueError("Cần 63 tên tỉnh cũ phân biệt")
    counts = Counter(r["province_code"] for r in mapping)
    if len(counts) != 34:
        raise ValueError("Phải có 34 tỉnh đích")
    for r in mapping:
        code = r["province_code"]
        clause = clauses.get(code, 24)
        expected = 1 if clause == 24 else 3 if clause in (4, 8, 14, 16, 19, 20) else 2
        if counts[code] != expected or clause != r["article_1_clause"]:
            raise ValueError(f"Sai khoản hoặc số đơn vị hợp thành: {r}")
    return {"as_of": "2025-07-01", "statistics": stats, "province_mapping": mapping}
