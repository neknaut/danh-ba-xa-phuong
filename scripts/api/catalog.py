"""Additional static API resources. Paths are relative to the existing v1 root."""
import re
from collections import defaultdict
from common import ROOT
from domains.geography import neighbors
from exporters.excel import workbook
from reports.quality import reports

ROUTES = {
    "health": ("health.json", "Kết quả dựng dữ liệu tĩnh"),
    "coverage": ("coverage.json", "Độ phủ theo tỉnh"),
    "quality": ("quality.json", "Số dòng theo nguồn và chênh lệch tổng thôn"),
    "versions": ("versions.json", "Phiên bản API và bộ dữ liệu"),
    "changelog": ("changelog.json", "Nhật ký thay đổi theo ngày hiệu lực"),
    "postal": ("postal/{code}.json", "Danh sách xã cùng mã bưu chính"),
    "neighbors": ("neighbors/{code}.json", "Giáp ranh ước tính từ đoạn biên chung OSM, ODbL"),
    "mapping": ("mapping/communes/{code}.json", "Biến động cấp xã có căn cứ từ 01/07/2025"),
    "province_search": ("search/{province}.json", "Chỉ mục tìm kiếm trong tỉnh"),
    "village_search": ("search/villages.json", "Tên thôn toàn quốc, mã xã và loại nguồn"),
    "province_csv": ("export/{province}.csv", "Danh mục xã dạng CSV"),
    "province_excel": ("export/{province}.xlsx", "Danh mục xã dạng Excel"),
}


def document(paths, plain):
    for key, (path, label) in ROUTES.items():
        schema, media = {"type": "object"}, "application/json"
        if key in ("coverage", "province_search", "village_search", "changelog"):
            schema = {"type": "array", "items": {"type": "object"}}
        if key == "province_csv":
            schema, media = {"type": "string"}, "text/csv"
        if key == "province_excel":
            schema = {"type": "string", "format": "binary"}
            media = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        entry = plain(label, schema, media)
        for name in re.findall(r"{(\w+)}", path):
            pattern = "^[0-9]{2}$" if name == "province" else "^[0-9]{5}$"
            if key == "neighbors":
                pattern = "^([0-9]{2}|[0-9]{5})$"
            desc, example = PARAMS.get(key, PARAMS["province"] if name == "province" else PARAMS["commune"])
            entry["get"]["parameters"] = [dict(name=name, required=True, **{"in": "path"}, description=desc,
                                                schema={"type": "string", "pattern": pattern}, example=example)]
        paths["/" + path] = entry


PARAMS = {"province": ("Mã tỉnh 2 chữ số", "01"), "commune": ("Mã xã 5 chữ số", "00004"),
          "postal": ("Mã bưu chính 5 chữ số", "11120"),
          "neighbors": ("Mã tỉnh 2 chữ số hoặc mã xã 5 chữ số", "00004")}

# Nhóm endpoint cho trang tài liệu: (tên, mô tả, tiền tố đường dẫn)
TAGS = [
    ("Tỉnh, thành phố", "34 tỉnh, thành phố"),
    ("Xã, phường, đặc khu", "3.321 đơn vị cấp xã, mã bưu chính, giáp ranh và biến động"),
    ("Thôn, tổ dân phố", "Tên thôn, tổ dân phố sau sắp xếp"),
    ("Cơ quan", "UBND, công an, thuế, hành chính công... kèm nguồn"),
    ("Tìm kiếm", "Chỉ mục để lọc phía trình duyệt"),
    ("Bản đồ", "Ranh giới GeoJSON từ OpenStreetMap, giấy phép ODbL"),
    ("Xuất dữ liệu", "Bảng phẳng JSON, CSV, Excel"),
    ("Lịch sử, thay đổi", "Đối chiếu trước 1/7/2025 và thay đổi sau đó"),
    ("Hệ thống", "Phiên bản, độ phủ, chất lượng, nguồn và tài liệu"),
]
# Thứ tự xét: từ khóa đầu tiên có trong đường dẫn quyết định nhóm
TAG_RULES = [("/historical/", 7), ("/geo/", 5), ("/export/", 6), ("/search", 4), ("village", 2), ("office", 3),
             ("communes", 1), ("/postal/", 1), ("/neighbors/", 1), ("/mapping/", 1), ("/provinces", 0),
             ("/changes", 7), ("/changelog", 7)]

FIELDS = {
    "code": "Mã đơn vị", "name": "Tên ngắn", "full_name": "Tên đầy đủ, có loại đơn vị",
    "type": "Loại", "type_name": "Tên loại", "name_en": "Tên tiếng Anh, không dấu",
    "full_name_en": "Tên đầy đủ tiếng Anh", "commune_count": "Số xã, phường, đặc khu",
    "province_code": "Mã tỉnh", "commune_code": "Mã xã", "postal_code": "Mã bưu chính",
    "postal_source_id": "Nguồn mã bưu chính", "island_source_id": "Nguồn xác định đơn vị đảo",
    "is_island": "Đơn vị hành chính đảo", "province": "Tỉnh chứa xã", "office_types": "Loại cơ quan đã có dữ liệu",
    "source": "Nguồn của dòng", "id": "Mã định danh", "level": "Cấp: province hoặc commune",
    "address": "Địa chỉ theo nguồn", "address_full": "Địa chỉ ghép đủ xã, tỉnh", "latitude": "Vĩ độ",
    "longitude": "Kinh độ", "phone": "Điện thoại cơ quan", "email": "Thư điện tử", "website": "Trang web",
    "facebook": "Trang Facebook chính thức", "zalo": "Zalo chính thức", "working_hours": "Giờ làm việc",
    "reception_schedule": "Lịch tiếp công dân", "notes": "Ghi chú", "sources": "Các nguồn của bản ghi",
    "title": "Tên văn bản hoặc trang", "issuer": "Cơ quan ban hành", "doc_number": "Số hiệu văn bản",
    "url": "Đường dẫn nguồn", "checked_date": "Ngày đối chiếu", "verification": "Cách xác nhận",
    "levels": "Cấp có loại cơ quan này", "count": "Số bản ghi",
}


def annotate(spec):
    """Thêm nhóm, operationId và mô tả trường cho tài liệu."""
    spec["tags"] = [{"name": n, "description": d} for n, d in TAGS]
    for path, item in spec["paths"].items():
        op = item["get"]
        op["tags"] = [TAGS[next((i for k, i in TAG_RULES if k in path), 8)][0]]
        op["operationId"] = re.sub(r"\W+", "_", path.strip("/").replace("{", "by_").replace("}", "")).strip("_")
    for schema in spec["components"]["schemas"].values():
        for part in [schema, *schema.get("allOf", [])]:
            props = part.get("properties", {})
            for name, prop in props.items():
                if name in FIELDS and "description" not in prop and "$ref" not in prop:
                    props[name] = {**prop, "description": FIELDS[name]}  # các trường có thể dùng chung dict
    return spec


def publish(root, prov, units, offices, villages, search, changes, generated, write, csv_write):
    coverage, quality = reports(prov, units, offices)
    write(root / "coverage.json", coverage)
    write(root / "quality.json", quality)
    version = next(line.split(":", 1)[1].strip().strip('"') for line in
                   (ROOT / "CITATION.cff").read_text(encoding="utf-8").splitlines() if line.startswith("version:"))
    write(root / "versions.json", dict(api="v1", citation_version=version, last_observation=generated,
                                       releases="https://github.com/neknaut/vietnam-administrative-database/releases"))
    write(root / "changelog.json", sorted(changes, key=lambda r: r["effective_date"], reverse=True))
    by_code = defaultdict(list)
    for change in changes:
        if change["level"] == "xa":
            by_code[change["code"]].append(change)
    post, rows, indexes = defaultdict(list), defaultdict(list), defaultdict(list)
    for code, u in units.items():
        pc = u["province_code"]
        row = dict(province_code=pc, province=prov[pc]["province_full_name"], unit_code=code,
                   commune=u["unit_full_name"], postal_code=u.get("postal_code") or "",
                   source_id=u["source_id"], postal_source_id=u.get("postal_source_id") or "")
        rows[pc].append(row)
        if row["postal_code"]:
            post[row["postal_code"]].append(row)
        write(root / f"mapping/communes/{code}.json",
              dict(code=code, current=row, since="2025-07-01", changes=by_code[code],
                   pre_merger_status="unavailable"))
    for postal, matches in post.items():
        write(root / f"postal/{postal}.json", dict(postal_code=postal, communes=matches))
    for item in search:
        indexes[item.get("province_code", item["code"])].append(item)
    for pc, items in rows.items():
        write(root / f"search/{pc}.json", indexes[pc])
        csv_write(root / f"export/{pc}.csv", items, list(items[0]))
        workbook(root / f"export/{pc}.xlsx", [list(items[0])] + [r.values() for r in items])
    write(root / "search/villages.json", [
        dict(name=v["full_name"], code=v["commune_code"], provisional=v["source"]["kind"] == "compiled_list")
        for v in villages])
    base = ROOT / "boundaries"
    for paths, key, codes in [(base.glob("provinces.geojson"), "province_code", prov),
                              (base.glob("communes/*.geojson"), "unit_code", units)]:
        for item in neighbors(paths, key, codes):
            write(root / ("neighbors/" + item["code"] + ".json"), item)
    write(root / "health.json", dict(status="built", last_observation=generated,
                                     provinces=len(prov), communes=len(units), offices=len(offices)))
