"""Chuyển Phụ lục I thông báo của Trung tâm Phục vụ hành chính công TP Hà Nội (điểm phục vụ
hành chính công thuộc UBND 126 xã, phường, từ 1/7/2025) sang data/offices/01-ha-noi.csv.

Bản chép: data/raw/01-ha-noi/ttpvhcc-ha-noi-phu-luc-I-2025.csv, lấy từ chữ của file PDF
"phụ lục I và II" mà báo Tuổi Trẻ đính kèm bài ngày 1/7/2025.

Cách đọc mỗi dòng:
- Dòng có nhiều điểm: lấy "Trụ sở chính" (hoặc trụ sở/điểm số 1) làm địa chỉ, ghi chú số điểm còn lại.
- Phần trong ngoặc nói về trụ sở cũ được bỏ khỏi địa chỉ, ghi vào notes.
- Bỏ đuôi ", thành phố Hà Nội" vì address_full sẽ tự thêm tên tỉnh.
- Số điện thoại có chữ "(tạm thời)" thì bỏ chữ đó và ghi vào notes; số viết sai mẫu thì không ghi.
- Dòng mà địa chỉ chính còn cấp cũ (thị trấn, huyện, "TT") thì chưa nạp, in ra khi chạy.

    python scripts/import_hanoi_hcc_2025.py
"""
import re
import sys
from common import ROOT, OFFICES_DIR, OFFICE_FIELDS, read_csv, replace_source_rows, load_ref
from offices import PHONE_RE, OLD_LEVEL_RE
from vn_text import norm_name

SRC = ROOT / "data" / "raw" / "01-ha-noi" / "ttpvhcc-ha-noi-phu-luc-I-2025.csv"
OUT = OFFICES_DIR / "01-ha-noi.csv"
SOURCE_ID, CHECKED = "hn-ttpvhcc-2025", "2026-12-23"
MAIN_RE = re.compile(r"(?:Trụ sở chính(?: tại)?\s*[:\-]|Trụ sở 1\s*:|Điểm số 1\s*:)\s*(.+?)(?:\.?\s*\((?=Tiếp nhận|Bộ phận|Trụ sở)|;|$)")
TAIL_RE = re.compile(r"[,.\s]*(?:,\s*)?(?:thành phố|Thành phố|TP)?\s*(?:Hà Nội|HN)\s*[.,]?\s*$")
EXTRA_RE = re.compile(r"(?:^|;\s*)(?:\d\.\s|Điểm hỗ trợ \d|Điểm số \d|Trụ sở \d)")


def parse(text):
    """Trả về (địa chỉ chính, ghi chú)."""
    notes = []
    m = MAIN_RE.search(text)
    addr = m.group(1) if m else text
    if m:
        n = len(EXTRA_RE.findall(text)) - 1
        if n > 0:
            notes.append(f"Văn bản liệt kê thêm {n} điểm tiếp nhận khác")
    paren = re.search(r"\s*\((Trụ sở[^)]*cũ[^)]*|[^)]*huyện[^)]*)\)\s*$", addr)
    if paren:
        notes.append("Văn bản ghi kèm trụ sở cũ trong ngoặc")
        addr = addr[:paren.start()]
    addr = re.sub(r"\s*,\s*,", ",", addr)
    addr = TAIL_RE.sub("", addr).strip(" ,.")
    return addr, notes


def main():
    _, units, _ = load_ref()
    by_name = {norm_name(u["unit_name"]): u for u in units.values() if u["province_code"] == "01"}
    out, problems, skipped = [], [], []
    for r in read_csv(SRC):
        u = by_name.get(norm_name(r["xa_phuong"]))
        if not u:
            problems.append(f"STT {r['stt']}: không khớp '{r['xa_phuong']}'")
            continue
        addr, notes = parse(r["diem_phuc_vu_hanh_chinh_cong"])
        if OLD_LEVEL_RE.search(addr) or re.search(r"\bTT\b", addr):
            skipped.append(f"STT {r['stt']} {r['xa_phuong']}: {addr}")
            continue
        phone = r["duong_day_nong"].strip()
        if re.search(r"\(tạm thời\)", phone, re.I):
            phone = re.sub(r"\s*\(tạm thời\)", "", phone, flags=re.I)
            notes.append("Đường dây nóng ghi là tạm thời")
        if phone and not PHONE_RE.match(phone):
            notes.append(f"Số đường dây nóng trong văn bản viết sai mẫu, chưa ghi")
            phone = ""
        out.append({f: "" for f in OFFICE_FIELDS} | {
            "office_id": f"{u['unit_code']}-hcc-1", "level": "xa", "province_code": "01",
            "unit_code": u["unit_code"], "unit_name": u["unit_name"], "office_type": "hcc",
            "name": f"Điểm phục vụ hành chính công {u['unit_type'].lower()} {u['unit_name']}",
            "address": addr, "phone": phone, "source_id": SOURCE_ID, "checked_date": CHECKED,
            "verification": "transcribed", "notes": "; ".join(notes)})
    if problems:
        sys.exit("\n".join(problems))
    replace_source_rows(OUT, SOURCE_ID, out, OFFICE_FIELDS)
    print(f"Đã ghi {len(out)} điểm phục vụ hành chính công vào {OUT.relative_to(ROOT)}")
    if skipped:
        print("Chưa nạp vì địa chỉ còn cấp cũ:\n  " + "\n  ".join(skipped))


if __name__ == "__main__":
    main()
