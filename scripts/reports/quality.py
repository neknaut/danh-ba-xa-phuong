"""Keep reported totals, row counts and verification separate."""
from collections import Counter
from audit_villages import audit


def reports(provinces, units, offices):
    coverage = []
    for code, province in provinces.items():
        rows = [o for o in offices if o["province_code"] == code]
        codes = {o["commune_code"] for o in rows if o["address"] and o["commune_code"]}
        communes = [u for u in units.values() if u["province_code"] == code]
        coverage.append(dict(province_code=code, name=province["province_full_name"],
                             communes=len(communes), communes_with_address=len(codes),
                             postal=sum(bool(u.get("postal_code")) for u in communes),
                             offices=len(rows), by_type=dict(Counter(o["type"] for o in rows))))
    checks = list(audit())
    return coverage, dict(provinces=checks, village_rows=sum(r["rows"] for r in checks),
                          compiled_list=sum(r["compiled_list"] for r in checks),
                          different_totals=sum(r["difference"] not in ("", 0) for r in checks),
                          no_reference=sum(r["reference_count"] == "" for r in checks))
