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
