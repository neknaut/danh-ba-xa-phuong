# Danh mục dữ liệu

Các bộ dữ liệu dùng chung [nguồn](sources.csv). Giữ đường dẫn cũ để ứng dụng đang dùng tiếp tục hoạt động. Mỗi bộ mới cần khai báo nguồn, mốc hiệu lực, đơn vị đo và schema trong datapackage.json.

- [Đơn vị hành chính](units/) — Danh mục tỉnh và xã hiện hành
- [Cơ quan](offices/) — Mỗi tỉnh một CSV
- [Thôn và tổ dân phố](villages/) — Tên và số lượng gốc giữ tại ../units/villages.csv và ../units/village-counts*.csv
- [Lịch sử địa giới](historical/) — Mốc gốc ở ../units/base/, biến động sau đó ở ../units/changes.csv
- [Dân số và diện tích](demographics/) — provinces-2025-07-01.csv ghi quy mô dân số (người) và diện tích tự nhiên (km²) theo khoản 1–23 Điều 1 Nghị quyết 202/2025/QH15
- [Đối chiếu địa chỉ](address_mapping/) — provinces-2025-07-01.csv nối 63 tên tỉnh, thành trước sắp xếp (bỏ tiền tố loại) với 34 mã tỉnh khi chính quyền mới vận hành
- [Bưu chính](postal/) — Dữ liệu gốc tại ../units/postal-codes.csv
- [Địa lý](geography/) — Ranh giới ở ../../boundaries/ theo ODbL
- [Y tế](healthcare/) — Dự kiến, chưa phát hành bộ dữ liệu riêng. 
- [Giáo dục](education/) — Dự kiến, chưa phát hành bộ dữ liệu riêng. 
- [Tư pháp](judicial/) — Dự kiến, chưa phát hành bộ dữ liệu riêng. 
- [Dịch vụ công](public_services/) — Dự kiến, chưa phát hành bộ dữ liệu riêng. 
- [Giao thông](transportation/) — Dự kiến, chưa phát hành bộ dữ liệu riêng. 

## Xuất từng nhóm

Từ thư mục gốc, dùng Python 3.12 và chạy các lệnh sau.

```bash
python scripts/build.py
python scripts/export_domain.py
python scripts/export_domain.py villages
python scripts/export_domain.py geography --out /tmp/vn-data
```

Lệnh không có tên nhóm liệt kê các nhóm đã có dữ liệu. Mặc định mỗi lần xuất ghi đè một tệp trong `exports/` sau khi đóng gói thành công. Giải nén để đọc `datapackage.json`, schema và giấy phép. Nhóm `geography` dùng ODbL và giữ ghi công OpenStreetMap. Các nhóm còn lại kèm danh mục nguồn và giấy phép CC BY 4.0.

## Quy trình mở rộng

1. Giữ một bản dữ liệu gốc. Với bộ mới, đặt CSV ở `data/<nhóm>/`, ghi nguồn trong `data/sources.csv` và mô tả mốc thời gian tại README của nhóm. Giữ mã có số 0 đầu dưới dạng chuỗi.
2. Khai báo tài nguyên trong [datapackage.json](../datapackage.json) với tên duy nhất, `domain`, đường dẫn, schema và giấy phép phù hợp. Lệnh xuất đọc trường `domain` trực tiếp. Nhóm `shared` cung cấp nguồn dùng chung.
3. Tách xử lý chuyên ngành vào `scripts/domains/`. Giữ các lệnh cũ trong `scripts/` và cập nhật đặc tả OpenAPI khi thêm đường dẫn.
4. Khi đổi dữ liệu thôn, chạy `python scripts/audit_villages.py`. Chạy `python scripts/build.py`, `python scripts/check_package.py`, `python scripts/build_api.py` và `python -m unittest discover -s tests` trước khi tạo PR.
