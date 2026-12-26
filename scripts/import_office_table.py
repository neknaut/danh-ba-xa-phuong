"""Nạp các bảng trụ sở cấp xã đã chép theo một mẫu chung vào data/offices/<tỉnh>.csv.

Mỗi bảng nằm ở data/raw/<tỉnh>/... với các cột:
    stt, ten_don_vi, tru_so_ubnd, trung_tam_hcc, cong_an, dien_thoai, ghi_chu (không bắt buộc)
Cột nào văn bản không có thì để trống. trung_tam_hcc ghi "cùng địa chỉ" khi văn bản nói
trung tâm ở cùng trụ sở UBND. Số điện thoại (nếu có) là số văn bản công bố cho đơn vị; văn bản
ghi nhiều số (cách nhau bằng ;) thì lấy số đầu. ten_don_vi là "cấp tỉnh" cho cơ quan cấp tỉnh.
ghi_chu là ghi chú của người chép về chỗ văn bản viết khác danh mục.

Cột thêm (không bắt buộc): email, website, gio_lam_viec (giờ làm việc như văn bản ghi),
ten_co_quan (tên cơ quan như văn bản ghi, dùng cho dòng cấp tỉnh), loai_hcc ("hcc" mặc định,
hoặc "diem_tiep_nhan" khi dòng là điểm tiếp nhận hồ sơ ngoài trụ sở chính). Mỗi đơn vị có thể
có nhiều điểm tiếp nhận; office_id đánh số theo thứ tự trong bảng.

Danh sách bảng và nguồn ở TABLES bên dưới. Chạy lại bao nhiêu lần cũng được: mỗi bảng chỉ
thay các dòng có source_id của nó.

    python scripts/import_office_table.py            # nạp tất cả
    python scripts/import_office_table.py 12         # chỉ tỉnh mã 12
"""
import re
import sys
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from offices import PHONE_RE, OLD_LEVEL_RE, EMAIL_RE, old_unit_names
from vn_text import address_lacks_detail, norm_name

CHECKED = "2026-12-23"
SAME = "cùng địa chỉ"
TABLES = [
    # (mã tỉnh, file kết quả, bảng chép, source_id, tên khác trong văn bản -> tên trong danh mục)
    ("12", "12-lai-chau.csv", "12-lai-chau/ubnd-hcc-lai-chau-2025.csv", "lc-ubnd-hcc-38-2025",
     {"hum bua": "hua bum"}),
    ("24", "24-bac-ninh.csv", "24-bac-ninh/ca-bac-ninh-2025.csv", "bn-ca-99-2025", {}),
    ("24", "24-bac-ninh.csv", "24-bac-ninh/co-quan-cap-tinh-2025.csv", "bn-tru-so-99-2025", {}),
    ("15", "15-lao-cai.csv", "15-lao-cai/ttpvhcc-tinh-lao-cai-2025.csv", "lca-ttpvhcc-tinh-2025", {}),
    ("56", "56-khanh-hoa.csv", "56-khanh-hoa/ttpvhcc-tinh-khanh-hoa-2025.csv", "kh-ttpvhcc-tinh-2025", {}),
    ("86", "86-vinh-long.csv", "86-vinh-long/ttpvhcc-tinh-vinh-long-2026.csv", "vl-ttpvhcc-tinh-2026", {}),
    ("22", "22-quang-ninh.csv", "22-quang-ninh/ttpvhcc-quang-ninh-152-2025.csv", "qni-ttpvhcc-152-2025", {}),
    ("51", "51-quang-ngai.csv", "51-quang-ngai/ttpvhcc-quang-ngai-391-2025.csv", "qng-ttpvhcc-391-2025", {}),
    ("68", "68-lam-dong.csv", "68-lam-dong/ttpvhcc-lam-dong-2025.csv", "ld-ttpvhcc-2025", {}),
    ("80", "80-tay-ninh.csv", "80-tay-ninh/ca-tay-ninh-2025.csv", "tn-ca-96-2025", {}),
    ("25", "25-phu-tho.csv", "25-phu-tho/ttpvhcc-phu-tho-2025.csv", "pt-ttpvhcc-148-2025", {}),
    ("14", "14-son-la.csv", "14-son-la/ubnd-hcc-son-la-2025.csv", "sl-tru-so-75-2025", {}),
    ("52", "52-gia-lai.csv", "52-gia-lai/co-quan-cap-tinh-2025.csv", "gl-tru-so-2025", {}),
    ("66", "66-dak-lak.csv", "66-dak-lak/ca-dak-lak-2025.csv", "dlk-ca-102-2025",
     {"m'đrắk": "m'drắk", "ea m'dróh": "ea m'droh"}),
    ("75", "75-dong-nai.csv", "75-dong-nai/ca-dong-nai-2025.csv", "dni-ca-95-2025", {}),
    ("20", "20-lang-son.csv", "20-lang-son/ca-lang-son-2025.csv", "ls-ca-65-2025", {}),
    ("20", "20-lang-son.csv", "20-lang-son/ubnd-lang-son-2025.csv", "ls-ubnd-65-2025", {}),
    ("96", "96-ca-mau.csv", "96-ca-mau/ca-ca-mau-2025.csv", "cm-ca-64-2025", {}),
    ("56", "56-khanh-hoa.csv", "56-khanh-hoa/ca-khanh-hoa-64-2025.csv", "kh-ca-64-2025",
     {"bắc ái đông": "bác ái đông", "khánh": "khánh vĩnh"}),
    ("38", "38-thanh-hoa.csv", "38-thanh-hoa/ca-tinh-thanh-hoa-2025.csv", "th-ca-tru-so-2025", {}),
    ("38", "38-thanh-hoa.csv", "38-thanh-hoa/ca-thanh-hoa-166-2025.csv", "th-ca-166-2025", {}),
    ("40", "40-nghe-an.csv", "40-nghe-an/ttpvhcc-nghe-an-2025.csv", "na-ttpvhcc-513-2025", {}),
    ("31", "31-hai-phong.csv", "31-hai-phong/ttpvhcc-hai-phong-2025.csv", "hp-ttpvhcc-2025", {}),
    ("96", "96-ca-mau.csv", "96-ca-mau/ttpvhcc-ca-mau-2025.csv", "cm-ttpvhcc-2025", {}),
    ("20", "20-lang-son.csv", "20-lang-son/ttpvhcc-lang-son-2025.csv", "ls-ttpvhcc-2025", {}),
    ("80", "80-tay-ninh.csv", "80-tay-ninh/ttpvhcc-tay-ninh-2025.csv", "tn-ttpvhcc-2025", {}),
    ("92", "92-can-tho.csv", "92-can-tho/ttpvhcc-can-tho-2025.csv", "ct-ttpvhcc-2025", {}),
    ("08", "08-tuyen-quang.csv", "08-tuyen-quang/ttpvhcc-tuyen-quang-78-2025.csv", "tq-ttpvhcc-78-2025", {}),
    # Các bảng dưới chép theo cột của văn bản; opts đổi tên cột và thêm quy tắc riêng (xem run)
    ("01", "01-ha-noi.csv", "01-ha-noi/729-TB-UBND-2025.csv", "hn-729-2025", {},
     {"cols": {"dia_chi_hien_nay": "tru_so_ubnd"},
      "keep": ("tru_so", {"ubnd": "", "chung": "Trụ sở chung Đảng ủy - UBND"})}),
    ("01", "01-ha-noi.csv", "01-ha-noi/ca-tp-ha-noi-126-tru-so-2025.csv", "hn-ca-126-2025", {},
     {"cols": {"ten_cong_an": "ten_don_vi", "tru_so_chinh": "cong_an"}}),
    ("01", "01-ha-noi.csv", "01-ha-noi/ttpvhcc-ha-noi-phu-luc-I-2025.csv", "hn-ttpvhcc-2025", {},
     {"cols": {"xa_phuong": "ten_don_vi", "diem_phuc_vu_hanh_chinh_cong": "trung_tam_hcc",
               "duong_day_nong": "dien_thoai"}}),
    ("48", "48-da-nang.csv", "48-da-nang/ubnd-da-nang-tru-so-2025.csv", "dn-ubnd-94-2025", {},
     {"phone_note": "Số điện thoại công bố cho đơn vị, văn bản không ghi riêng của UBND hay của trung tâm"}),
    ("75", "75-dong-nai.csv", "75-dong-nai/ttpvhcc-dong-nai-2025.csv", "dni-hcc-95-2025", {"đăk nhau": "đak nhau"},
     {"cols": {"dia_chi_ttpvhcc": "trung_tam_hcc"}}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/ca-tphcm-tru-so-2025.csv", "hcm-ca-168-2025", {},
     {"cols": {"ten_cong_an": "ten_don_vi", "tru_so_chinh": "cong_an"}}),
    ("19", "19-thai-nguyen.csv", "19-thai-nguyen/ttpvhcc-tinh-thai-nguyen-106-2025.csv", "tn-ttpvhcc-tinh-106-2025", {}),
    ("46", "46-hue.csv", "46-hue/ca-hue-40-2025.csv", "hue-ca-40-2025", {}, {"paren_note": True}),
    ("22", "22-quang-ninh.csv", "22-quang-ninh/tru-so-quang-ninh-166-2025.csv", "qni-tru-so-166-2025", {},
     {"old_mid": True, "keep_other": True}),
    ("38", "38-thanh-hoa.csv", "38-thanh-hoa/ttpvhcc-thanh-hoa-1179-2025.csv", "th-ttpvhcc-1179-2025", {},
     {"keep_other": True}),
    ("46", "46-hue.csv", "46-hue/ttpvhcc-hue-232-2025.csv", "hue-ttpvhcc-232-2025", {}, {"keep_other": True}),
    ("46", "46-hue.csv", "46-hue/tru-so-hue-237-2025.csv", "hue-tru-so-237-2025", {}, {"keep_other": True}),
    ("52", "52-gia-lai.csv", "52-gia-lai/ttpvhcc-tinh-gia-lai-2025.csv", "gl-ttpvhcc-tinh-2025", {}, {"keep_other": True}),
    ("52", "52-gia-lai.csv", "52-gia-lai/ttpvhcc-binh-dinh-cu-264-2025.csv", "ld-gl-ttpvhcc-58-2025", {}, {"keep_other": True}),
    ("86", "86-vinh-long.csv", "86-vinh-long/ca-vinh-long-124-2025.csv", "ld-vl-ca-124-2025", {}, {"keep_other": True}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/ld-hcm-xuyenmoc-2025.csv", "ld-hcm-xuyenmoc-2025", {}, {"keep_other": True}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/ld-hcm-chauduc-2025.csv", "ld-hcm-chauduc-2025", {}, {"keep_other": True}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/ld-hcm-phumy-2025.csv", "ld-hcm-phumy-2025", {}, {"keep_other": True}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/ld-hcm-baria-2025.csv", "ld-hcm-baria-2025", {}, {"keep_other": True}),
    ("80", "80-tay-ninh.csv", "80-tay-ninh/ct-tn-ubnd-96-2025.csv", "ct-tn-ubnd-96-2025", {}, {"keep_other": True}),
    ("31", "31-hai-phong.csv", "31-hai-phong/vnb-hp-ubnd-114-2025.csv", "vnb-hp-ubnd-114-2025", {}, {"keep_other": True}),
    ("92", "92-can-tho.csv", "92-can-tho/ld-ct-ca-103-2025.csv", "ld-ct-ca-103-2025", {}, {"keep_other": True}),
    ("25", "25-phu-tho.csv", "25-phu-tho/tt-pt-ca-gplx-2025.csv", "tt-pt-ca-gplx-2025", {}, {"keep_other": True}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/ld-hcm-vungtau-2025.csv", "ld-hcm-vungtau-2025", {}, {"keep_other": True}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/ld-hcm-longdat-2025.csv", "ld-hcm-longdat-2025", {}, {"keep_other": True}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/ld-hcm-tru-so-moi-2025.csv", "ld-hcm-tru-so-moi-2025", {}, {"keep_other": True}),
    ("79", "79-ho-chi-minh.csv", "79-ho-chi-minh/vnn-hcm-binhduong-2025.csv", "vnn-hcm-binhduong-2025", {}, {"keep_other": True}),
    ("56", "56-khanh-hoa.csv", "56-khanh-hoa/tb-kh-tru-so-259-2025.csv", "kh-tru-so-259-2025", {}, {"keep_other": True, "drop_cu": True}),
    ("08", "08-tuyen-quang.csv", "08-tuyen-quang/tb-tq-ttpvhcc-08-2025.csv", "tq-ttpvhcc-08-2025", {}, {"keep_other": True}),
    ("91", "91-an-giang.csv", "91-an-giang/cv-ag-tru-so-2002-2025.csv", "ag-tru-so-2002-2025", {}, {"keep_other": True, "drop_cu": True, "own_unit_only": True}),
    ("37", "37-ninh-binh.csv", "37-ninh-binh/tb-nb-ttpvhcc-156-2026.csv", "nb-ttpvhcc-156-2026", {}, {"keep_other": True}),
]
PROVINCE_ROW = "cấp tỉnh"
TYPE_NAMES = {"ubnd": "Ủy ban nhân dân", "hcc": "Trung tâm Phục vụ hành chính công", "cong_an": "Công an"}
MULTI_RE = re.compile(r"(?:^|:\s*)(?:trụ sở chính(?: tại)?|trụ sở 1|điểm số 1|cơ sở 1)\s*[:\-]\s*([^;]+)(.*)$", re.I)
# "(trụ sở UBND huyện X cũ)": văn bản tả nơi đặt trụ sở theo tòa nhà cũ, không phải địa chỉ
OLD_PLACE_RE = re.compile(r"\s*\(([^()]*\b(?:cũ|huyện)\b[^()]*)\)\s*$", re.I)
# Tên trong bảng công an: "Công an phường X", "CAP X" (công an phường), "CAX X" (công an xã)
CA_RE = re.compile(r"^(?:công an|CA[PX])\s+", re.I)
DESC_RE = re.compile(r"\.?\s*\((?=Tiếp nhận|Bộ phận|Trụ sở)")
# "(phường X cũ)" giữa địa chỉ: văn bản còn tả nơi đặt theo đơn vị hoặc tòa nhà cũ
# "(trụ sở Ủy ban nhân dân xã X)" cuối địa chỉ, kể cả khi không ghi "cũ"
PAREN_NOTE_RE = re.compile(r"\s*\(((?:trụ sở|ủy ban)[^()]*)\)\s*\.?\s*$", re.I)
OLD_MID_RE = re.compile(r"\([^()]*\bcũ\b[^()]*\)", re.I)
TEMP_RE = re.compile(r"\s*\(tạm thời\)", re.I)
PREFIX_RE = re.compile(r"^(xã|phường|đặc khu)\s+", re.I)


def main_site(addr):
    """Văn bản ghi nhiều cơ sở thì lấy trụ sở chính (hoặc cơ sở 1); trả về (địa chỉ, số cơ sở khác)."""
    m = MULTI_RE.search(re.sub(r"^\d+\.\s*", "", addr.strip()))  # danh sách đánh số "1. Trụ sở chính: ..."
    if not m:
        return addr, 0
    # bỏ phần tả việc tiếp nhận trong ngoặc sau địa chỉ: "... (Tiếp nhận hồ sơ ...)"
    return DESC_RE.split(m.group(1))[0], m.group(2).count(";")


def phone_ok(phone):
    """Di động 10 chữ số, máy bàn (02x) 11 chữ số."""
    digits = re.sub(r"\D", "", phone.replace("+84", "0", 1))
    return bool(PHONE_RE.match(phone)) and len(digits) == (11 if digits.startswith("02") else 10)


OTHER_SPELLINGS = {"Đắk Lắk": ["Đăk Lăk", "Đắk Lắc"], "Hồ Chí Minh": ["Hồ Chí"], "Hà Nội": ["HN"], "Thanh Hóa": ["Thanh Hoá"]}


def clean(addr, province_name):
    """Bỏ đuôi tên tỉnh (address_full tự thêm), kể cả khi văn bản ghi "tỉnh X" trước khi đổi tên."""
    names = "|".join(re.escape(n) for n in [province_name] + OTHER_SPELLINGS.get(province_name, []))
    addr = re.sub(r",\s*(?:tỉnh|t\.|thành phố|tp\.?)?\s*(?:" + names + r")\s*\.?\s*$", "", addr.strip(), flags=re.I)
    return re.sub(r"\s*,\s*,", ",", addr).strip(" ,.")


def own_unit_bad(addr, unit_name):
    """Địa chỉ không ghi xã, phường, đặc khu nào, hoặc ghi tên khác với đơn vị của dòng."""
    names = re.findall(r"\b(?:xã|phường|đặc khu)\s+([^,()]+)", addr, re.I)
    return not names or any(norm_name(x) != norm_name(unit_name) for x in names)


def run(code, out_name, raw, source_id, alias, opts, provinces, units):
    """opts (không bắt buộc): cols = đổi tên cột của bản chép sang cột chuẩn; keep = (cột, {giá trị:
    ghi chú}) chỉ nạp dòng có giá trị đó; phone_note = ghi chú thêm cho dòng có số điện thoại;
    paren_note = coi "(trụ sở ...)" cuối địa chỉ là ghi chú dù không ghi "cũ"; old_mid = bỏ (và in ra) địa chỉ còn "(... cũ)" ở giữa; drop_cu = bỏ (và in ra) địa chỉ còn chữ "cũ" ở bất kỳ đâu; own_unit_only = bỏ (và in ra) địa chỉ không ghi tên xã, phường hoặc ghi tên khác với đơn vị của dòng; keep_other = office_id đã có từ nguồn khác
    với địa chỉ khác thì giữ dòng đã có, bỏ dòng của bảng này và in ra."""
    prov = provinces[code]
    by_name = {norm_name(u["unit_name"]): u for u in units.values() if u["province_code"] == code}
    rows, problems, skipped, thin, other = [], [], [], [], []
    out = OFFICES_DIR / out_name
    taken = {r["office_id"]: r["address"] for r in read_csv(out) if r["source_id"] != source_id} \
        if opts.get("keep_other") and out.exists() else {}
    seq = {}
    pname = prov["province_name"]
    cols, keep = opts.get("cols", {}), opts.get("keep")
    for r in read_csv(ROOT / "data" / "raw" / raw):
        r = {cols.get(k, k): v for k, v in r.items()}
        if keep and r[keep[0]] not in keep[1]:
            continue
        top = r["ten_don_vi"].strip().lower() == PROVINCE_ROW
        if not top:
            key = norm_name(PREFIX_RE.sub("", CA_RE.sub("", r["ten_don_vi"].strip())))
            u = by_name.get(alias.get(key, key))  # norm_name đã đổi dấu nháy cong thành thẳng
            if not u:
                problems.append(f"{raw} STT {r.get('stt', '')}: không khớp '{r['ten_don_vi']}'")
                continue
        notes = [r["ghi_chu"].strip()] if r.get("ghi_chu", "").strip() else []
        if keep and keep[1][r[keep[0]]]:
            notes.append(keep[1][r[keep[0]]])
        raw_phone = r.get("dien_thoai", "")
        if TEMP_RE.search(raw_phone):
            raw_phone = TEMP_RE.sub("", raw_phone)
            notes.append("Đường dây nóng ghi là tạm thời")
        phones = [p.strip() for p in re.split(r"[;/]", raw_phone) if p.strip()]
        if phones and opts.get("phone_note"):
            notes.append(opts["phone_note"])
        phone = phones[0] if phones else ""
        if phone and not phone_ok(phone):
            notes.append("Số điện thoại đầu tiên trong văn bản viết sai mẫu, chưa ghi")
            phone = ""
        if len(phones) > 1:
            notes.append(f"Văn bản ghi thêm {len(phones) - 1} số điện thoại khác")
        email = r.get("email", "").strip()
        if email and not EMAIL_RE.match(email):
            notes.append("Thư điện tử trong văn bản viết sai mẫu, chưa ghi")
            email = ""
        base = {f: "" for f in OFFICE_FIELDS} | {
            "email": email, "website": r.get("website", "").strip(),
            "working_hours": r.get("gio_lam_viec", "").strip(),
            "level": "tinh" if top else "xa", "province_code": code,
            "unit_code": "" if top else u["unit_code"], "unit_name": "" if top else u["unit_name"],
            "phone": phone, "source_id": source_id, "checked_date": CHECKED, "verification": "transcribed",
            "notes": "; ".join(notes)}
        ubnd = clean(r.get("tru_so_ubnd", ""), pname)
        hcc = r.get("trung_tam_hcc", "").strip()
        hcc = ubnd if hcc == SAME else clean(hcc, pname)
        ca = clean(r.get("cong_an", ""), pname)
        hcc_type = r.get("loai_hcc", "").strip() or "hcc"
        for typ, addr in (("ubnd", ubnd), (hcc_type, hcc), ("cong_an", ca)):
            if not addr:
                continue
            addr, extra = main_site(addr)
            addr = clean(addr, pname)
            m = OLD_PLACE_RE.search(addr) or (opts.get("paren_note") and PAREN_NOTE_RE.search(addr)) or None
            if m:
                addr = clean(addr[:m.start()], pname)
            row_notes = base["notes"]
            if extra:
                row_notes = "; ".join(filter(None, [row_notes, f"Văn bản ghi thêm {extra} cơ sở khác"]))
            if m:
                row_notes = "; ".join(filter(None, [row_notes, f"Văn bản ghi đặt tại {m.group(1)}"]))
            if OLD_LEVEL_RE.search(addr) or re.search(r"\bTT\b", addr):
                skipped.append(f"STT {r.get('stt', '')} {r['ten_don_vi']} ({typ}): {addr}")
                continue
            if ((opts.get("old_mid") and OLD_MID_RE.search(addr)) or (opts.get("drop_cu") and re.search(r"\bcũ\b", addr, re.I))
                    or list(old_unit_names(addr, code, units))
                    or (opts.get("own_unit_only") and not top and own_unit_bad(addr, u["unit_name"]))):
                skipped.append(f"STT {r.get('stt', '')} {r['ten_don_vi']} ({typ}): {addr}")
                continue
            if address_lacks_detail(addr, set(by_name) | {norm_name(pname)}):
                thin.append(f"STT {r.get('stt', '')} {r['ten_don_vi']} ({typ}): {addr}")
                continue
            owner = code if top else u["unit_code"]
            name = r.get("ten_co_quan", "").strip()
            if top and not name:
                name = f"{TYPE_NAMES[typ]} {prov['province_full_name'][0].lower() + prov['province_full_name'][1:]}"
            seq[(owner, typ)] = seq.get((owner, typ), 0) + 1  # giữ số thứ tự theo bảng, kể cả dòng bị bỏ
            oid = f"{owner}-{typ}-{seq[(owner, typ)]}"
            if oid in taken and taken[oid] != addr.strip(" ,."):
                other.append(f"{oid} {r['ten_don_vi']}: '{addr.strip(' ,.')}', đã có '{taken[oid]}'")
                continue
            rows.append(base | {"office_id": f"{owner}-{typ}-{seq[(owner, typ)]}", "office_type": typ, "name": name,
                                "address": addr.strip(" ,."), "notes": row_notes})
    if problems:
        sys.exit("\n".join(problems))
    replace_source_rows(out, source_id, rows, OFFICE_FIELDS)
    print(f"{raw}: ghi {len(rows)} dòng vào data/offices/{out_name}")
    for s in skipped:
        print(f"  chưa nạp vì địa chỉ còn cấp cũ: {s}")
    for s in thin:
        print(f"  chưa nạp vì chỉ ghi tên xã hoặc cơ quan, chưa có số nhà, đường, thôn: {s}")
    for s in other:
        print(f"  chưa nạp vì lệch địa chỉ nguồn khác đã có (giữ nguồn đã có): {s}")


def main(argv):
    provinces, units, _ = load_ref()
    for t in TABLES:
        if not argv or t[0] in argv:
            run(*t[:5], t[5] if len(t) > 5 else {}, provinces, units)


if __name__ == "__main__":
    main(sys.argv[1:])
