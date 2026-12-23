"""Hằng số, đường dẫn và hàm dùng chung."""
import csv
import os
from pathlib import Path

ROOT = Path(os.environ.get("DBCQ_ROOT", Path(__file__).resolve().parent.parent))
DATA = ROOT / "data"
UNITS_DIR = DATA / "units"
BASE_DIR = UNITS_DIR / "base"
BASE_PROVINCES_CSV = BASE_DIR / "provinces-2025-07-01.csv"
BASE_UNITS_CSV = BASE_DIR / "communes-2025-07-01.csv"
CHANGES_CSV = UNITS_DIR / "changes.csv"
ISLANDS_CSV = UNITS_DIR / "islands.csv"
POSTAL_CSV = UNITS_DIR / "postal-codes.csv"
VILLAGE_COUNTS_CSV = UNITS_DIR / "village-counts.csv"  # số thôn, tổ dân phố từng xã
VILLAGE_PROVINCE_CSV = UNITS_DIR / "village-counts-provinces.csv"  # tổng theo tỉnh
VILLAGES_CSV = UNITS_DIR / "villages.csv"  # tên từng thôn, tổ dân phố
PROVINCES_CSV = UNITS_DIR / "provinces.csv"   # hiện hành = base + changes (sinh bởi apply_changes.py)
UNITS_CSV = UNITS_DIR / "communes.csv"
SOURCES_CSV = DATA / "sources.csv"
OFFICES_DIR = DATA / "offices"
DIST = ROOT / "dist"

BASE_PROVINCE_FIELDS = ["province_code", "province_name", "province_full_name", "source_id"]
BASE_UNIT_FIELDS = ["unit_code", "unit_name", "unit_full_name", "unit_type", "province_code", "source_id"]
PROVINCE_FIELDS = ["province_code", "province_name", "province_full_name", "province_type",
                   "name_en", "full_name_en", "source_id", "updated_by"]
UNIT_FIELDS = ["unit_code", "unit_name", "unit_full_name", "unit_type", "province_code",
               "name_en", "full_name_en", "is_island", "island_source_id", "postal_code", "postal_source_id",
               "source_id", "updated_by"]
ISLAND_FIELDS = ["unit_code", "unit_full_name", "province_code", "source_id"]
VILLAGE_COUNT_FIELDS = ["unit_code", "unit_full_name", "province_code", "count_before", "count_after", "source_id"]
VILLAGE_PROVINCE_FIELDS = ["province_code", "province_full_name", "count_before", "count_after", "status",
                           "as_of", "source_id"]
VILLAGE_FIELDS = ["unit_code", "unit_full_name", "province_code", "village_type", "village_name",
                  "formed_from", "source_id"]
# Loại thôn, tổ dân phố theo tên gọi ghi trong văn bản của địa phương
VILLAGE_TYPES = {"thon": "Thôn", "to_dan_pho": "Tổ dân phố", "ap": "Ấp", "khom": "Khóm", "ban": "Bản",
                 "buon": "Buôn", "lang": "Làng", "khu_pho": "Khu phố", "khu": "Khu", "xom": "Xóm",
                 "plei": "Plei", "soc": "Sóc", "khu_dan_cu": "Khu dân cư", "to": "Tổ",
                 "khu_vuc": "Khu vực", "khoi": "Khối", "tieu_khu": "Tiểu khu", "bon": "Bon", "pho": "Phố",
                 "bon_jrai": "Bôn", "ploi": "Plơi"}
VILLAGE_STATUS = {"done": "Đã hoàn thành sắp xếp", "plan": "Theo phương án được duyệt, chưa có tin hoàn thành"}
POSTAL_FIELDS = ["unit_code", "unit_full_name", "province_code", "postal_code", "source_id"]
CHANGE_FIELDS = ["change_id", "effective_date", "level", "code", "field", "old_value", "new_value",
                 "source_id", "notes"]
SOURCE_FIELDS = ["source_id", "kind", "issuer", "doc_number", "issued_date", "title", "url",
                 "accessed_date", "notes"]

OFFICE_FIELDS = [
    "office_id",           # mã định danh ổn định: <mã đơn vị>-<loại>-<số thứ tự>
    "level",               # tinh | xa
    "province_code",
    "unit_code",           # bắt buộc khi level=xa, để trống khi level=tinh
    "unit_name",
    "office_type",
    "name",                # tên cơ quan như nguồn ghi (bắt buộc với office_type=khac)
    "address",
    "latitude", "longitude",
    "phone", "email", "website", "facebook", "zalo",
    "working_hours",
    "reception_schedule",  # lịch tiếp công dân
    "source_id",           # khoá sang data/sources.csv
    "checked_date",        # ngày đối chiếu gần nhất với nguồn (YYYY-MM-DD)
    "verification",
    "notes",
]
# Các cột mang giá trị (được gộp theo office_id và giữ nguồn riêng cho từng cột)
VALUE_FIELDS = ["name", "address", "latitude", "longitude", "phone", "email", "website",
                "facebook", "zalo", "working_hours", "reception_schedule"]
GROUPED = {"coordinates": ("latitude", "longitude")}

LEVELS = {"tinh": "Cấp tỉnh", "xa": "Cấp xã"}

OFFICE_TYPES = {
    #  mã            tên                                              cấp áp dụng
    "ubnd":           ("Uỷ ban nhân dân",                             {"tinh", "xa"}),
    "hcc":            ("Trung tâm phục vụ hành chính công",           {"tinh", "xa"}),
    "diem_tiep_nhan": ("Điểm tiếp nhận hồ sơ (ngoài trụ sở chính)",   {"tinh", "xa"}),
    "cong_an":        ("Công an",                                     {"tinh", "xa"}),
    "tram_y_te":      ("Trạm y tế",                                   {"xa"}),
    "thue":           ("Cơ quan thuế (Thuế tỉnh, thành phố; Thuế cơ sở)", {"tinh"}),
    "benh_vien":      ("Bệnh viện công lập",                          {"tinh"}),
    "trung_tam_y_te": ("Trung tâm y tế (khu vực)",                    {"tinh"}),
    "truong_thpt":    ("Trường trung học phổ thông công lập",         {"tinh"}),
    "truong_hoc":     ("Trường mầm non, tiểu học, THCS công lập",     {"xa"}),
    "khac":           ("Cơ quan hành chính công khác (ghi rõ ở name)", {"tinh", "xa"}),
}

# Loại có nhiều cơ sở trên một đơn vị: bắt buộc ghi tên ở cột name
NAMED_TYPES = {"khac", "benh_vien", "trung_tam_y_te", "truong_thpt", "truong_hoc"}

VERIFICATION = {
    "transcribed": "Chép từ nguồn, chưa có người thứ hai đối chiếu",
    "checked": "Đã đối chiếu lại với nguồn hoặc xác nhận trực tiếp",
    "stale_suspected": "Có dấu hiệu đã thay đổi so với nguồn",
}

SOURCE_KINDS = {
    "official_document": "Văn bản của cơ quan nhà nước (quyết định, thông báo...)",
    "government_page": "Trang web cơ quan nhà nước (.gov.vn)",
    "news_reprint": "Báo chí đăng lại văn bản, có ghi số hiệu văn bản gốc",
    "news": "Tin báo chí (báo có giấy phép) ghi số liệu, địa chỉ; dùng khi chưa có văn bản hay trang nhà nước",
    "field_check": "Người đóng góp xác nhận trực tiếp (gọi điện, đến tận nơi)",
    "map": "Định vị trên bản đồ (ghi rõ bản đồ ở notes)",
    "official_social": "Trang mạng xã hội chính thức của cơ quan",
    "compiled_list": "Bảng tổng hợp do người đóng góp gửi; dùng tạm, chưa đối chiếu văn bản nhà nước",
}


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_header(path):
    with open(path, encoding="utf-8", newline="") as f:
        return next(csv.reader(f), [])


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def replace_source_rows(path, source_id, rows, fields):
    """Ghi các dòng của một nguồn vào file cơ quan, giữ nguyên dòng của các nguồn khác.

    Nhờ vậy mỗi script import chỉ đụng tới phần của mình và chạy lại bao nhiêu lần cũng được.
    """
    keep = [r for r in read_csv(path) if r["source_id"] != source_id] if path.exists() else []
    allrows = sorted(keep + rows, key=lambda r: (r["office_id"], r["source_id"]))
    write_csv(path, allrows, fields)
    return len(keep)


def load_ref():
    """Trả về (provinces, units, sources) dạng dict; rỗng nếu file chưa có."""
    prov = {r["province_code"]: r for r in read_csv(PROVINCES_CSV)} if PROVINCES_CSV.exists() else {}
    units = {r["unit_code"]: r for r in read_csv(UNITS_CSV)} if UNITS_CSV.exists() else {}
    srcs = {r["source_id"]: r for r in read_csv(SOURCES_CSV)} if SOURCES_CSV.exists() else {}
    return prov, units, srcs
