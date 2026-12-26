"""Tạo data/units/base/communes-2025-07-01.csv từ danh mục chính thức của Cục Thống kê.

Nguồn: "Phụ lục I - Danh mục và mã số các đơn vị hành chính cấp xã", kèm Công văn
1027/CTK-CSCL ngày 25/6/2025, theo Quyết định 19/2025/QĐ-TTg. Tải từ:
https://www.nso.gov.vn/wp-content/uploads/2025/06/Danh-sach-va-ma-so-cac-don-vi-hanh-chinh-cap-xa.pdf

Cách dùng:
    python scripts/importers/units_pdf.py Danh-sach-va-ma-so-cac-don-vi-hanh-chinh-cap-xa.pdf
    python scripts/importers/units_pdf.py danh-sach.txt      # nếu đã tự chuyển PDF sang text

Cần lệnh `pdftotext` (gói poppler-utils) khi đọc PDF.
Mã tỉnh không có trong phụ lục này: script gán mã tỉnh theo tên, dựa vào
data/units/base/provinces-2025-07-01.csv (Quyết định 19/2025/QĐ-TTg).
Sau đó chạy scripts/apply_changes.py để có danh mục hiện hành.
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import BASE_UNITS_CSV as UNITS_CSV, BASE_UNIT_FIELDS as UNIT_FIELDS, BASE_PROVINCES_CSV as PROVINCES_CSV, read_csv, write_csv
from vn_text import nfc, norm_name

SOURCE_ID = "nso-1027-2025"
UNIT_TYPES = ("Đặc khu", "Phường", "Xã")
ROW = re.compile(r"^\s*(\d{1,4})\s+(\d{5})\s+(.+?)\s*$")
TP_ABBR = re.compile(r"\s+(?:Tp|TP|T\.P)\.?\s+(?=[^\d]+$)")
PROV_SPLIT = re.compile(r"\s+((?:Thành phố|Tỉnh)\s+\S.*)$")


def pdf_text(path: Path) -> str:
    if path.suffix.lower() == ".txt":
        return path.read_text(encoding="utf-8")
    try:
        out = subprocess.run(["pdftotext", "-layout", str(path), "-"], check=True,
                             capture_output=True)
    except FileNotFoundError:
        sys.exit("Không tìm thấy lệnh pdftotext. Cài poppler-utils hoặc tự chuyển PDF sang .txt")
    return out.stdout.decode("utf-8")


def parse(text: str, province_names=()):
    """province_names: tên đầy đủ các tỉnh đã biết; dùng để tách cột tỉnh ở cuối dòng."""
    suffixes = sorted(province_names, key=len, reverse=True)
    rows, problems = [], []
    for line in nfc(text).splitlines():
        m = ROW.match(line)
        if not m:
            continue
        stt, code, rest = m.groups()
        # Tách cột tỉnh: ưu tiên khoảng trắng >= 2, nếu không thì lấy lần xuất hiện
        # cuối cùng của "Thành phố"/"Tỉnh" đứng sau tên đơn vị.
        parts = re.split(r"\s{2,}", rest)
        # Phụ lục viết tắt "Tp" cho một số thành phố, ví dụ "Tp Hải Phòng"
        rest = TP_ABBR.sub(" Thành phố ", rest)
        known = next((p for p in suffixes if rest.endswith(" " + p)), None)
        if known:
            unit, prov = rest[: -len(known)], known
        elif len(parts) >= 2:
            unit, prov = parts[0], " ".join(parts[1:])
        else:
            pm = PROV_SPLIT.search(rest)
            if not pm:
                problems.append(line.strip())
                continue
            unit, prov = rest[:pm.start()], pm.group(1)
        unit, prov = unit.strip(), " ".join(prov.split())
        utype = next((t for t in UNIT_TYPES if unit.startswith(t + " ")), None)
        if not utype or not prov.startswith(("Thành phố ", "Tỉnh ")):
            problems.append(line.strip())
            continue
        rows.append({"stt": int(stt), "unit_code": code, "unit_full_name": unit,
                     "unit_name": unit[len(utype) + 1:], "unit_type": utype,
                     "province_full_name": prov})
    return rows, problems


def main(path: str):
    prov_rows = read_csv(PROVINCES_CSV) if PROVINCES_CSV.exists() else []
    rows, problems = parse(pdf_text(Path(path)), [p["province_full_name"] for p in prov_rows])
    if problems:
        print(f"{len(problems)} dòng có số thứ tự và mã nhưng không tách được cột:")
        for p in problems[:20]:
            print("   ", p)
    codes = [r["unit_code"] for r in rows]
    dup = {c for c in codes if codes.count(c) > 1}
    if dup:
        sys.exit(f"Mã bị lặp: {sorted(dup)[:10]}")
    prov_by_name = {norm_name(p["province_full_name"]): p["province_code"] for p in prov_rows}
    missing_prov = sorted({r["province_full_name"] for r in rows if norm_name(r["province_full_name"]) not in prov_by_name})
    out = [{
        "unit_code": r["unit_code"], "unit_name": r["unit_name"], "unit_full_name": r["unit_full_name"],
        "unit_type": r["unit_type"], "province_code": prov_by_name.get(norm_name(r["province_full_name"]), ""),
        "source_id": SOURCE_ID,
    } for r in sorted(rows, key=lambda r: r["unit_code"])]
    write_csv(UNITS_CSV, out, UNIT_FIELDS)
    print(f"Đã ghi {len(out)} đơn vị vào {UNITS_CSV}. Số thứ tự lớn nhất trong nguồn: {max((r['stt'] for r in rows), default=0)}.")
    if missing_prov:
        print(f"Chưa có mã tỉnh cho {len(missing_prov)} tỉnh, cần thêm vào {PROVINCES_CSV}:")
        for p in missing_prov:
            print("   ", p)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
