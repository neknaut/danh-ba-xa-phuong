# Ranh giới tỉnh, xã từ OpenStreetMap

**© OpenStreetMap contributors**, giấy phép [ODbL 1.0](LICENSE). Thư mục này tách riêng khỏi
dữ liệu CC BY 4.0 ở `data/` và `dist/`.

Ranh giới lấy từ OpenStreetMap vì chưa có nguồn nhà nước cho phép dùng lại. Hình do cộng đồng
OSM vẽ, có thể lệch so với địa giới chính thức. **Diện tích (`area_km2`) và khung bao (`bbox`)
được tính từ hình OSM, không phải số liệu chính thức.**

## Tệp

| Tệp | Nội dung |
|---|---|
| `provinces.geojson` | 34 tỉnh, thành phố |
| `communes/<mã tỉnh>-<tên>.geojson` | Xã, phường, đặc khu của từng tỉnh |
| `index.csv` | Mỗi đơn vị một dòng: mã, quan hệ OSM, `area_km2`, khung bao, cách khớp (`mã` hoặc `tên`) |
| `match-report.md` | Số đơn vị khớp theo tỉnh, đơn vị OSM chưa có, khớp không chắc |
| `metadata.json` | Ngày dữ liệu OSM, độ làm gọn hình |

Mỗi feature mang `unit_code` (hoặc `province_code`) theo mã chính thức của repo, nên ghép
được với `data/units/communes.csv`. Hình đã làm gọn khoảng 22 m; diện tích tính trên hình gốc,
theo ellipsoid WGS84.

## Nguồn và cách tạo

Tạo một lần từ file Việt Nam của Geofabrik `vietnam-261222.osm.pbf` (dữ liệu OSM ngày
22/12/2026, xem `metadata.json`). Công cụ tách file đã gỡ khỏi repo sau khi nạp dữ liệu; mã
nằm trong lịch sử git (commit 2b038f4, `scripts/build_boundaries.py`) nếu cần tạo lại.

## Cách ghép mã

- Tỉnh: quan hệ `boundary=administrative`, `admin_level=4`, so tên với `data/units/provinces.csv`.
- Xã, phường, đặc khu: quan hệ `admin_level` 6 đến 9 có tên bắt đầu bằng "Xã", "Phường" hoặc
  "Đặc khu". Gán tỉnh theo vị trí (điểm trong hình nằm trong tỉnh nào), rồi khớp theo mã thống kê
  nếu OSM có ghi, không thì theo tên trong cùng tỉnh. Tên trùng mà không phân biệt được thì bỏ qua
  và ghi vào báo cáo, không đoán.
- Bỏ qua quan hệ có `end_date` đã qua.
- Tỉnh có quan hệ OSM không dựng được hình (Khánh Hòa, lần tạo 22/12/2026): xã nằm ngoài mọi
  tỉnh được gán theo tên, ranh giới tỉnh là hình ghép các xã đã khớp (`geometry_method`).
