"""Đọc, gộp và kiểm tra dữ liệu cơ quan. Dùng chung cho validate.py và build.py."""
import re
from collections import defaultdict
from datetime import date

from vn_text import nfc, norm_name
from common import (OFFICES_DIR, OFFICE_FIELDS, VALUE_FIELDS, GROUPED, LEVELS, OFFICE_TYPES,
                    VERIFICATION, SOURCE_FIELDS, SOURCE_KINDS, SOURCES_CSV, read_csv, read_header)

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PHONE_RE = re.compile(r"^(\+84|0)\d[\d .]{7,13}\d$")
EMAIL_RE = re.compile(r"^[^@\s;]+@[^@\s;]+\.[a-z]{2,}$", re.I)
FILE_RE = re.compile(r"^(\d{2})-[a-z0-9-]+\.csv$")
ID_RE = re.compile(r"^(\d{2}|\d{5})-([a-z_]+)-(\d+)$")
# "huyện lộ", "đường huyện" là tên đường, không phải cấp huyện
OLD_LEVEL_RE = re.compile(r"\b(quận|huyện(?!\s+lộ)|thị xã|thị trấn)\b(?<!đường huyện)", re.I)
# Tên đơn vị cấp xã nêu trong địa chỉ: đầu một đoạn (sau dấu phẩy, chấm phẩy, ngoặc) hoặc chữ "xã/phường" viết thường
UNIT_MENTION_RE = re.compile(
    r"(?:^|(?<=[,;(])\s*)(?i:xã|phường|đặc khu)\s+(.+?)(?=\s*(?:[,;()]|$))"
    r"|(?<=\s)(?:xã|phường)\s+(.+?)(?=\s*(?:[,;()]|$))")
# Trước tên xã là các từ này thì đó là tên đường hoặc tòa nhà, không phải địa giới
NOT_UNIT_BEFORE = re.compile(r"(?:ubnd|trụ sở|ủy ban nhân dân|liên|đường)\s*$", re.I)
_COMMUNE_NAMES = {}


def old_unit_names(address, province_code, units):
    """Tên xã, phường, đặc khu trong địa chỉ không có trong danh mục hiện hành của tỉnh.

    Bỏ qua tên ghi kèm "cũ" để chỉ đường, ví dụ "Khu 8 (xã Tứ Hiệp cũ), xã Đan Thượng"."""
    if province_code not in _COMMUNE_NAMES:
        _COMMUNE_NAMES[province_code] = sorted(
            {norm_name(u["unit_name"]) for u in units.values() if u["province_code"] == province_code},
            key=len, reverse=True)
    names = _COMMUNE_NAMES[province_code]
    bad = []
    address = nfc(address)
    for m in UNIT_MENTION_RE.finditer(address):
        text = m.group(1) or m.group(2)
        if re.search(r"\bcũ\b", text, re.I) or re.match(r"\s*\(cũ\)", address[m.end():], re.I):
            continue
        if NOT_UNIT_BEFORE.search(address[:m.start()]):
            continue
        key = norm_name(text)
        if not any(key == n or key.startswith(n + " ") for n in names):
            bad.append(text)
    return bad


URL_RULES = {
    "website": re.compile(r"^https://[^\s/]+\.[a-z]{2,}(/\S*)?$", re.I),
    "facebook": re.compile(r"^https://(www\.|m\.)?facebook\.com/\S+$", re.I),
    "zalo": re.compile(r"^https://(zalo\.me|oa\.zalo\.me)/\S+$", re.I),
}


def _date_ok(v):
    if not DATE_RE.match(v):
        return False
    try:
        return date.fromisoformat(v) <= date.today()
    except ValueError:
        return False


def check_sources(srcs, errors):
    if SOURCES_CSV.exists() and read_header(SOURCES_CSV) != SOURCE_FIELDS:
        errors.append(f"sources.csv: tiêu đề cột phải là {','.join(SOURCE_FIELDS)}")
    for sid, s in srcs.items():
        e = lambda m: errors.append(f"sources.csv [{sid}]: {m}")
        if not re.match(r"^[a-z0-9][a-z0-9-]+$", sid):
            e("source_id chỉ gồm chữ thường không dấu, số và dấu gạch ngang")
        if s["kind"] not in SOURCE_KINDS:
            e(f"kind phải thuộc {sorted(SOURCE_KINDS)}")
        if not s["title"]:
            e("thiếu title")
        if s["url"] and not s["url"].startswith("https://"):
            e("url phải bắt đầu bằng https://")
        for f in ("issued_date", "accessed_date"):
            if s[f] and not _date_ok(s[f]):
                e(f"{f} không hợp lệ: {s[f]}")
        if not s["accessed_date"]:
            e("thiếu accessed_date")


def read_rows(errors):
    """Đọc mọi file data/offices/*.csv, trả về list (file, dòng, row)."""
    rows = []
    for path in sorted(OFFICES_DIR.glob("*.csv")):
        if not FILE_RE.match(path.name):
            errors.append(f"{path.name}: tên file phải là <mã tỉnh>-<tên-không-dấu>.csv")
            continue
        if read_header(path) != OFFICE_FIELDS:
            errors.append(f"{path.name}: tiêu đề cột phải đúng thứ tự: {','.join(OFFICE_FIELDS)}")
            continue
        for i, r in enumerate(read_csv(path), start=2):
            rows.append((path.name, i, r))
    return rows


def check_row(fname, line, r, prov, units, srcs, errors):
    e = lambda m: errors.append(f"{fname}:{line}: {m}")
    fprov = fname[:2]
    if r["level"] not in LEVELS:
        return e(f"level phải là {sorted(LEVELS)}")
    if r["office_type"] not in OFFICE_TYPES:
        return e(f"office_type phải là {sorted(OFFICE_TYPES)}")
    if r["level"] not in OFFICE_TYPES[r["office_type"]][1]:
        e(f"office_type '{r['office_type']}' không dùng cho cấp '{r['level']}'")
    if r["province_code"] != fprov:
        e(f"province_code '{r['province_code']}' khác mã tỉnh của tên file ({fprov})")
    if prov and r["province_code"] not in prov:
        e(f"province_code '{r['province_code']}' không có trong data/units/provinces.csv")
    if r["level"] == "xa":
        u = units.get(r["unit_code"])
        if not units:
            e("chưa có data/units/communes.csv; xem data/units/README.md")
        elif not u:
            e(f"unit_code '{r['unit_code']}' không có trong danh mục")
        else:
            if u["province_code"] and u["province_code"] != r["province_code"]:
                e(f"đơn vị {r['unit_code']} thuộc tỉnh {u['province_code']}, không phải {r['province_code']}")
            if r["unit_name"] != u["unit_name"]:
                e(f"unit_name '{r['unit_name']}' khác danh mục '{u['unit_name']}'")
    elif r["unit_code"] or r["unit_name"]:
        e("cơ quan cấp tỉnh để trống unit_code và unit_name")
    m = ID_RE.match(r["office_id"])
    owner = r["unit_code"] if r["level"] == "xa" else r["province_code"]
    if not m or m.group(1) != owner or m.group(2) != r["office_type"]:
        e(f"office_id phải có dạng {owner}-{r['office_type']}-<số>, đang là '{r['office_id']}'")
    if r["office_type"] == "khac" and not r["name"]:
        e("office_type=khac cần ghi tên cơ quan ở cột name")
    if r["source_id"] not in srcs:
        e(f"source_id '{r['source_id']}' chưa khai báo trong data/sources.csv")
    if r["verification"] not in VERIFICATION:
        e(f"verification phải là {sorted(VERIFICATION)}")
    if not _date_ok(r["checked_date"]):
        e(f"checked_date phải là ngày YYYY-MM-DD không ở tương lai, đang là '{r['checked_date']}'")
    if not any(r[f] for f in VALUE_FIELDS):
        e("dòng không có thông tin nào")
    if r["address"] and OLD_LEVEL_RE.search(r["address"]):
        e("địa chỉ còn cấp quận/huyện/thị xã/thị trấn; ghi theo địa chính 2 cấp (xã/phường, tỉnh)")
    if r["address"] and units and r["province_code"] in prov:
        for name in old_unit_names(r["address"], r["province_code"], units):
            e(f"địa chỉ ghi '{name}' không có trong danh mục xã, phường của tỉnh; không nạp tên đơn vị cũ")
    if bool(r["latitude"]) != bool(r["longitude"]):
        e("cần cả latitude và longitude")
    for f, lo, hi in (("latitude", 8.0, 23.5), ("longitude", 102.0, 117.9)):
        if r[f]:
            try:
                v = float(r[f])
                if not lo <= v <= hi:
                    e(f"{f} nằm ngoài lãnh thổ Việt Nam: {r[f]}")
                if len(r[f].split(".")[-1]) > 6:
                    e(f"{f} tối đa 6 chữ số thập phân")
            except ValueError:
                e(f"{f} không phải số: {r[f]}")
    for p in filter(None, (x.strip() for x in r["phone"].split(";"))):
        if not PHONE_RE.match(p):
            e(f"số điện thoại không hợp lệ: '{p}'")
    for x in filter(None, (x.strip() for x in r["email"].split(";"))):
        if not EMAIL_RE.match(x):
            e(f"email không hợp lệ: '{x}'")
    for f, rx in URL_RULES.items():
        if r[f] and not rx.match(r[f]):
            e(f"{f} không đúng định dạng: '{r[f]}'")


def merge(rows, errors):
    """Gộp các dòng cùng office_id; mỗi cột giữ nguồn của dòng đã cung cấp nó.

    Hai dòng cho cùng một cột hai giá trị khác nhau là xung đột, trừ khi một dòng
    có verification=stale_suspected (khi đó giá trị của dòng còn lại được dùng).
    """
    by_id = defaultdict(list)
    for fname, line, r in rows:
        by_id[r["office_id"]].append((fname, line, r))
    merged = []
    for oid, items in sorted(by_id.items()):
        base = items[0][2]
        for f in ("level", "province_code", "unit_code", "unit_name", "office_type"):
            if len({it[2][f] for it in items}) > 1:
                errors.append(f"{oid}: các dòng cùng office_id khác nhau ở cột {f}")
        rec = {k: base[k] for k in ("office_id", "level", "province_code", "unit_code", "unit_name", "office_type")}
        values, prov = {}, {}
        groups = [(g, cols) for g, cols in GROUPED.items()] + [(f, (f,)) for f in VALUE_FIELDS
                                                               if not any(f in c for c in GROUPED.values())]
        for key, cols in groups:
            cands = [(it, tuple(it[2][c] for c in cols)) for it in items if any(it[2][c] for c in cols)]
            live = [c for c in cands if c[0][2]["verification"] != "stale_suspected"] or cands
            if len({v for _, v in live}) > 1:
                where = ", ".join(f"{it[0]}:{it[1]}" for it, _ in live)
                errors.append(f"{oid}: cột {key} có giá trị khác nhau ở {where}")
            if live:
                it, v = max(live, key=lambda c: c[0][2]["checked_date"])
                for c, val in zip(cols, v):
                    values[c] = val
                prov[key] = {k: it[2][k] for k in ("source_id", "checked_date", "verification")}
        rec.update({f: values.get(f, "") for f in VALUE_FIELDS})
        rec["notes"] = "; ".join(dict.fromkeys(it[2]["notes"] for it in items if it[2]["notes"]))
        rec["provenance"] = prov
        merged.append(rec)
    return merged
