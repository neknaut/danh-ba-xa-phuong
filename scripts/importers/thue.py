"""Nạp địa chỉ Thuế tỉnh, thành phố và Thuế cơ sở vào data/offices/.

Hai bản chép, cùng từ trang thông tin điện tử của từng Thuế tỉnh, thành phố (https://<trang>.gdt.gov.vn):
- data/raw/thue/thue-tinh-2026.csv: phần "Địa chỉ", "Điện thoại" ở chân trang; source_id "gdt-<trang>-2026".
- data/raw/thue/thue-2026.csv: trang "Địa chỉ cơ quan Thuế" (mục Giới thiệu), gồm Thuế tỉnh (cap "tinh")
  và Thuế cơ sở (cap "co_so"); source_id "gdt-dc-<trang>-2026".
Thuế tỉnh có office_id <mã>-thue-1; Thuế cơ sở N có <mã>-thue-<100N + thứ tự địa điểm> (trang có thể ghi
nhiều địa điểm cho một Thuế cơ sở). Thuế tỉnh lấy ở chân trang nếu đạt, không thì ở trang địa chỉ. Số đơn vị theo Quyết định 1376/QĐ-CT
ngày 30/6/2025 của Cục Thuế: 34 Thuế tỉnh, thành phố và 350 Thuế cơ sở.

Chỉ nạp địa chỉ theo địa giới sau 1/7/2025 (xem CLAUDE.md): có tên xã, phường, đặc khu đúng danh mục
của tỉnh, không còn quận, huyện, thị xã, thị trấn hay thành phố trực thuộc tỉnh. Chi cục Thuế, Đội
Thuế (tổ chức cũ) không nạp. Dòng bị bỏ được in ra để người chép xem lại.

    python scripts/importers/thue.py
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from importers.office_table import clean, phone_ok
from new_province import slug
from offices import OLD_LEVEL_RE
from vn_text import address_lacks_detail, norm_name

# Tên tỉnh có thể đứng trần ở cuối địa chỉ ("..., Nghệ An")
PROVINCE_NAMES = {norm_name(p["province_name"]) for p in load_ref()[0].values()}

FOOTER = ROOT / "data" / "raw" / "thue" / "thue-tinh-2026.csv"
SRC = ROOT / "data" / "raw" / "thue" / "thue-2026.csv"
CHECKED = "2026-12-23"
# Trang dùng gạch ngang để ngăn các phần địa chỉ: đổi thành dấu phẩy (giữ gạch trong "CC - 02")
SEP_RE = re.compile(r"\s*[–-]\s*(?=(?:[Pp]hường|[Xx]ã|[Đđ]ặc khu|[Tt]ỉnh|[Tt]hành phố|[Đđ]ường|[Đđ]ại lộ|TP)\b)")
UNIT_RE = re.compile(r"(?:\b(?:xã|phường|đặc khu)|\bP\.)\s*(.+?)\s*(?=[,;.\-–]|\s(?:tỉnh|thành phố|TP)\b|$)", re.I)
EMAIL_IN_RE = re.compile(r"(?:email|e-mail)\s*:?\s*([\w.+-]+@[\w.-]+\w)", re.I)
CO_SO_RE = re.compile(r"^\s*thuế\s+c[ơở]\s+sở\s+(\d+)\b", re.I)
CITY_RE = re.compile(r"\b(?:thành phố|T\.?P\.?)\s*([^,;.\-–]+)", re.I)


def new_address_problem(addr, names, cities):
    """Trả về lý do nếu địa chỉ chưa theo địa giới 2 cấp, rỗng nếu đạt.

    cities: tên các tỉnh là thành phố trực thuộc trung ương (theo data/units/provinces.csv).
    """
    if OLD_LEVEL_RE.search(addr):
        return "còn quận, huyện, thị xã hoặc thị trấn"
    if any(norm_name(c) not in cities for c in CITY_RE.findall(addr)):
        return "còn thành phố trực thuộc tỉnh"
    units = [norm_name(m.strip()) for m in UNIT_RE.findall(addr)]
    if not units:
        return "không ghi xã, phường"
    # Tên có gạch ngang ("Cam Ly - Đà Lạt") bị UNIT_RE cắt ở dấu gạch: so cả câu
    if not any(" - " in n and n in norm_name(addr) for n in names) and not any(u in names for u in units):
        return "tên xã, phường không có trong danh mục của tỉnh"
    if address_lacks_detail(addr, names | PROVINCE_NAMES):
        return "chỉ ghi tên xã hoặc cơ quan, chưa có số nhà, đường, thôn"
    return ""


def office(r, code, prov, names, cities, src, oid, name, skipped):
    """Một dòng cơ quan thuế, hoặc None (và ghi lý do) nếu địa chỉ chưa theo địa giới mới."""
    addr = clean(SEP_RE.sub(", ", r["dia_chi"].replace("\u200d", "")), prov["province_name"])
    why = new_address_problem(r["dia_chi"].replace("\u200d", ""), names, cities) or new_address_problem(addr, names, cities)
    if why:
        skipped.append(f"{code} {name} ({src}): {why}: {r['dia_chi']}")
        return None
    notes = [r["ghi_chu"]] if r.get("ghi_chu") else []
    email = EMAIL_IN_RE.search(r["dien_thoai"])
    phone = re.split(r"[;,]", EMAIL_IN_RE.sub("", r["dien_thoai"]))[0].strip()
    if phone and not phone_ok(phone):
        notes.append("Số điện thoại trên trang viết theo mẫu cũ hoặc sai mẫu, chưa ghi")
        phone = ""
    return {f: "" for f in OFFICE_FIELDS} | {
        "office_id": oid, "level": "tinh", "province_code": code, "office_type": "thue",
        "name": name, "address": addr, "phone": phone, "email": email.group(1) if email else "", "website": f"https://{r['trang']}.gdt.gov.vn",
        "source_id": src, "checked_date": CHECKED, "verification": "transcribed", "notes": "; ".join(notes)}


def main():
    provinces, units, _ = load_ref()
    names = defaultdict(set)
    for u in units.values():
        names[u["province_code"]].add(norm_name(u["unit_name"]))
    cities = {norm_name(p["province_name"]) for p in provinces.values() if p["province_type"] == "Thành phố"}
    rows, skipped, have_tinh, seq = defaultdict(list), [], set(), defaultdict(int)
    # Chân trang trước: Thuế tỉnh lấy ở đây nếu đạt, không thì lấy ở trang địa chỉ
    for r in read_csv(FOOTER):
        code = r["province_code"]
        prov = provinces[code]
        src = f"gdt-{r['trang']}-2026"
        rows[(code, src)]
        o = office(r, code, prov, names[code], cities, src, f"{code}-thue-1", f"Thuế {lower_first(prov)}", skipped)
        if o:
            rows[(code, src)].append(o)
            have_tinh.add(code)
    for r in read_csv(SRC):
        code = r["province_code"]
        prov = provinces[code]
        src = f"gdt-dc-{r['trang']}-2026"
        rows[(code, src)]
        if r["cap"] == "tinh":
            if code in have_tinh or not r["dia_chi"]:
                continue
            oid, name = f"{code}-thue-1", f"Thuế {lower_first(prov)}"
        else:
            # Chi cục Thuế, Đội Thuế là tổ chức trước 1/7/2025; trang viết tên mới không đều tay
            m = CO_SO_RE.match(r["ten"].replace("\u200d", ""))
            if not m:
                skipped.append(f"{code} {r['ten']} ({src}): không phải Thuế cơ sở, là tổ chức cũ")
                continue
            num = int(m.group(1))
            # Một Thuế cơ sở có thể có nhiều địa điểm; trang ghi địa điểm trong ngoặc sau tên
            seq[(code, num)] += 1
            place = re.search(r"\(([^()]+)\)\s*$", r["ten"])
            oid = f"{code}-thue-{100 * num + seq[(code, num)]}"
            name = f"Thuế cơ sở {num} {lower_first(prov)}" + (f" ({place.group(1).strip()})" if place else "")
        o = office(r, code, prov, names[code], cities, src, oid, name, skipped)
        if o:
            rows[(code, src)].append(o)
    total = 0
    for (code, src), rs in sorted(rows.items()):
        out = OFFICES_DIR / f"{code}-{slug(provinces[code]['province_name'])}.csv"
        if rs or out.exists():
            replace_source_rows(out, src, rs, OFFICE_FIELDS)
        total += len(rs)
    print(f"Nạp {total} cơ quan thuế; chưa nạp {len(skipped)} dòng:")
    for s in skipped:
        print("  " + s)


def lower_first(prov):
    full = prov["province_full_name"]
    return full[0].lower() + full[1:]


if __name__ == "__main__":
    main()
