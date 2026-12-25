# Ranh giới tỉnh, xã từ OpenStreetMap

**© OpenStreetMap contributors**, giấy phép [ODbL 1.0](LICENSE). Thư mục này tách riêng khỏi
dữ liệu CC BY 4.0 ở `data/` và `dist/`.

Ranh giới lấy từ OpenStreetMap vì chưa có nguồn nhà nước cho phép dùng lại. Hình do cộng đồng
OSM vẽ, có thể lệch so với địa giới chính thức. **Diện tích (`area_km2`) và khung bao (`bbox`)
được tính từ hình OSM, không phải số liệu chính thức.**

## Tệp

| Tệp | Nội dung |
|---|---|
| `provinces.geojson` | 34 tỉnh, thành phố (hình ghép các xã của tỉnh) |
| `communes/<mã tỉnh>-<tên>.geojson` | Xã, phường, đặc khu của từng tỉnh |
| `index.csv` | Mỗi đơn vị một dòng: mã, quan hệ OSM, `area_km2`, khung bao, cách khớp (`mã` hoặc `tên`) |
| `match-report.md` | Số đơn vị khớp theo tỉnh, đơn vị OSM chưa có, khớp không chắc |
| `metadata.json` | Ngày dữ liệu OSM, độ làm gọn hình |
| `sources/osm-islands.geojson` | Đảo thuộc quần đảo Hoàng Sa, Trường Sa (OSM chưa có quan hệ hành chính cho hai đặc khu) |

Mỗi feature mang `unit_code` (hoặc `province_code`) theo mã chính thức của repo, nên ghép
được với `data/units/communes.csv`. Hình đã làm gọn khoảng 22 m; diện tích tính trên hình gốc,
theo ellipsoid WGS84.

## Tạo lại trên máy của bạn

Bản hiện có tạo từ `vietnam-261222.osm.pbf` của Geofabrik (dữ liệu OSM ngày 22/12/2026, xem
`metadata.json`). Khi OSM cập nhật, tạo lại như sau. Cần Python 3.9 trở lên; file Việt Nam
nặng vài trăm MB nên không để trong repo.

1. Tải `vietnam-latest.osm.pbf` từ trang Geofabrik, mục Asia → Vietnam:
   https://download.geofabrik.de/asia/vietnam.html
2. Mở terminal ở thư mục repo, cài thư viện:

   ```bash
   python -m pip install "osmium>=4,<5" "shapely>=2,<3" "pyproj>=3.6,<4"
   ```

3. Chạy (thay đường dẫn tới file vừa tải):

   ```bash
   python scripts/build_boundaries.py ~/Downloads/vietnam-latest.osm.pbf
   ```

   Script chạy vài phút, ghi đè các tệp trong `boundaries/` (trừ `LICENSE` và `README.md`)
   và in tỷ lệ khớp. Xem `match-report.md` để biết đơn vị nào OSM chưa có, rồi cập nhật dòng
   "Ranh giới" trong mục Hiện có gì của README.

Tuỳ chọn: `--tolerance 0` giữ nguyên hình (tệp lớn hơn nhiều), `--out <thư mục>` ghi ra chỗ khác.

Cập nhật riêng hình hai quần đảo (tải từ Overpass API, không cần file `.pbf`), rồi dựng lại lớp tỉnh
từ hình các xã đã có:

```bash
python -m pip install "shapely>=2,<3" "pyproj>=3.6,<4"
python scripts/fetch_islands.py
python scripts/build_boundaries.py --from-communes
```

## Cách ghép mã

- Tỉnh: quan hệ `boundary=administrative`, `admin_level=4`, so tên với `data/units/provinces.csv`.
- Xã, phường, đặc khu: quan hệ `admin_level` 6 đến 9 có tên bắt đầu bằng "Xã", "Phường" hoặc
  "Đặc khu". Gán tỉnh theo vị trí (điểm trong hình nằm trong tỉnh nào), rồi khớp theo mã thống kê
  nếu OSM có ghi, không thì theo tên trong cùng tỉnh. Tên trùng mà không phân biệt được thì bỏ qua
  và ghi vào báo cáo, không đoán.
- Bỏ qua quan hệ có `end_date` đã qua.
- Tỉnh có quan hệ OSM không dựng được hình (Khánh Hòa, lần tạo 22/12/2026): xã nằm ngoài mọi
  tỉnh được gán theo tên.
- **Hình tỉnh là hình ghép các xã của tỉnh** (`geometry_method`), không dùng hình quan hệ cấp tỉnh:
  quan hệ đó trên OSM tính cả vùng biển, nên bờ biển thành đường thẳng, đảo ven bờ chìm trong biển,
  quanh đảo xa (Bạch Long Vĩ) có vòng tròn lãnh hải, và diện tích tỉnh ven biển bị tính gấp nhiều lần.
  Lỗ bên trong hình ghép (xã chưa có hình) được lấp. `osm_relation_id` vẫn ghi quan hệ cấp tỉnh để tra.
- **Đặc khu Hoàng Sa (Đà Nẵng) và Đặc khu Trường Sa (Khánh Hòa)**: OSM chưa có quan hệ hành chính.
  Hình là phần đất các đảo trong khung bao từng quần đảo (`natural=coastline`, `place=island|islet`,
  bỏ `natural=reef`), tải bằng `scripts/fetch_islands.py`; feature ghi `geometry_source` và `map_label`.
  Tỉnh chứa đơn vị này có `label_points` để vẽ nhãn quần đảo trên bản đồ.
