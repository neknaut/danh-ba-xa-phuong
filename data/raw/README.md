# Bản chép nguyên văn

Mỗi thư mục con `<mã tỉnh>-<tên>/` chứa bản chép **giữ nguyên chữ** của văn bản nguồn
(kể cả lỗi chính tả, viết tắt), cùng một script `scripts/import_*.py` chuyển sang
`data/offices/`. Nhờ vậy ai cũng đối chiếu lại được từng ô với văn bản gốc.

| Thư mục | Văn bản | Trạng thái |
|---|---|---|
| `00-ca-nuoc/nso-1027-2025-phu-luc-I.txt` | Phụ lục I kèm Công văn 1027/CTK-CSCL ngày 25/6/2025 của Cục Thống kê | Đủ 3.321 dòng; nạp vào `data/units/base/` bằng `scripts/import_units_pdf.py` |
| `01-ha-noi/729-TB-UBND-2025.csv` | Thông báo 729/TB-UBND ngày 25/6/2025 của UBND TP Hà Nội | Đã chép STT 1–85 / 126; nạp bằng `scripts/import_hanoi_729.py` |
| `01-ha-noi/ca-tp-ha-noi-126-tru-so-2025.csv` | Danh sách trụ sở 126 Công an cấp xã của Công an TP Hà Nội (ảnh trên Báo Đại biểu Nhân dân, 2/7/2025) | Đủ 126 dòng, cột trụ sở chính; nạp bằng `scripts/import_hanoi_ca_2025.py` |
| `01-ha-noi/ttpvhcc-ha-noi-phu-luc-I-2025.csv` | Phụ lục I thông báo của Trung tâm Phục vụ hành chính công TP Hà Nội: điểm phục vụ hành chính công 126 xã, phường (PDF báo Tuổi Trẻ đính kèm, 1/7/2025) | Đủ 126 dòng; 4 dòng (Thanh Trì, Vân Đình, Hòa Xá, Mỹ Đức) chưa nạp vì địa chỉ còn cấp cũ; nạp bằng `scripts/import_hanoi_hcc_2025.py` |
| `79-ho-chi-minh/ca-tphcm-tru-so-2025.csv` | Danh sách trụ sở chính Công an cấp xã của Công an TP Hồ Chí Minh (ảnh trên Báo Sài Gòn Giải Phóng, 1/7/2025) | Đủ 168 dòng (167 phường, xã và đặc khu Côn Đảo); 10 đồn công an chưa chép; nạp bằng `scripts/import_hcm_ca_2025.py` |
| `48-da-nang/ubnd-da-nang-tru-so-2025.csv` | Thông báo địa chỉ trụ sở UBND và Trung tâm phục vụ hành chính công 94 đơn vị cấp xã của UBND TP Đà Nẵng (Tạp chí Thương hiệu và Công luận, 29/6/2025) | Đủ 94 dòng; nạp bằng `scripts/import_danang_2025.py` |
| `75-dong-nai/ttpvhcc-dong-nai-2025.csv` | Danh sách địa chỉ Trung tâm phục vụ hành chính công 95 xã, phường do Chủ tịch UBND tỉnh Đồng Nai công bố (Báo Đại biểu Nhân dân, 29/6/2025) | Đủ 95 dòng; 3 dòng (Cẩm Mỹ, Định Quán, Trị An) chưa nạp vì địa chỉ còn ghi thị trấn cũ; nạp bằng `scripts/import_dongnai_hcc_2025.py` |
| `12-lai-chau/ubnd-hcc-lai-chau-2025.csv` | Địa chỉ trụ sở UBND và Trung tâm phục vụ hành chính công 38 xã, phường tỉnh Lai Châu (báo Tuổi Trẻ, 2/7/2025) | Đủ 38 dòng; nạp bằng `scripts/import_office_table.py 12` |
| `24-bac-ninh/ca-bac-ninh-2025.csv` | Tên gọi, địa chỉ trụ sở 99 Công an xã, phường tỉnh Bắc Ninh (báo Tuổi Trẻ, 1/7/2025) | Đủ 99 dòng; nơi có nhiều cơ sở lấy trụ sở chính; nạp bằng `scripts/import_office_table.py 24` |
| `24-bac-ninh/co-quan-cap-tinh-2025.csv` | Trụ sở UBND tỉnh và Trung tâm Phục vụ hành chính công tỉnh Bắc Ninh (báo Tuổi Trẻ, 28/6/2025) | 1 dòng cấp tỉnh; bài không ghi trụ sở từng xã |
| `80-tay-ninh/ca-tay-ninh-2025.csv` | Trụ sở 96 Công an xã, phường tỉnh Tây Ninh (báo Tuổi Trẻ, 3/7/2025) | Đủ 96 dòng; dòng 45 bài ghi Tân Lập nhưng địa chỉ ở Tân Tập, đã xếp vào Tân Tập và ghi chú; nạp bằng `scripts/import_office_table.py 80` |
| `25-phu-tho/ttpvhcc-phu-tho-2025.csv` | Địa chỉ Trung tâm Phục vụ hành chính công tỉnh Phú Thọ và 148 xã, phường (báo Tuổi Trẻ, 4/7/2025) | Đủ 148 xã cộng 1 dòng cấp tỉnh; 4 dòng (Mai Châu, Mường Vang, Tam Dương, Thanh Thủy) chưa nạp vì địa chỉ còn ghi thị trấn hoặc huyện cũ; nạp bằng `scripts/import_office_table.py 25` |
| `14-son-la/ubnd-hcc-son-la-2025.csv` | Địa chỉ trụ sở làm việc (Đảng ủy, HĐND, UBND) và Trung tâm phục vụ hành chính công 75 xã, phường Sơn La (báo Tuổi Trẻ, 3/7/2025) | 74 dòng nạp; Chiềng Lao bài không ghi địa chỉ; có Trung tâm hành chính công tỉnh |
| `52-gia-lai/co-quan-cap-tinh-2025.csv` | Trụ sở UBND tỉnh Gia Lai (báo Tuổi Trẻ, 3/7/2025) | 1 dòng; trụ sở cấp xã trong bài chỉ ghi tên trụ sở cũ |
| `66-dak-lak/ca-dak-lak-2025.csv` | Thông báo địa chỉ trụ sở 102 Công an cấp xã của Công an tỉnh Đắk Lắk (trang congan.daklak.gov.vn, 8/7/2025) | Đủ 102 dòng; nạp bằng `scripts/import_office_table.py 66` |
| `75-dong-nai/ca-dong-nai-2025.csv` | Địa chỉ trụ sở Công an 95 xã, phường tỉnh Đồng Nai (Báo Đại biểu Nhân dân, 3/7/2025) | 94 dòng; dòng Lộc Hưng ghi trùng địa chỉ với Tân Hưng nên bỏ |
| `20-lang-son/ca-lang-son-2025.csv` | Công an tỉnh Lạng Sơn công bố địa chỉ trụ sở chính 65 Công an xã, phường (trang congan.langson.gov.vn, 4/7/2025) | Đủ 65 dòng |
| `96-ca-mau/ca-ca-mau-2025.csv` | Công an tỉnh Cà Mau thông báo trụ sở làm việc 64 Công an xã, phường (trang congan.camau.gov.vn, 14/7/2025) | 63 dòng và trụ sở Công an tỉnh; dòng Ninh Quới ghi trùng địa chỉ với Cái Nước nên bỏ |
| `thue/thue-tinh-2026.csv` | Chân trang trang thông tin điện tử của từng Thuế tỉnh, thành phố (`<trang>.gdt.gov.vn`), đọc ngày 23/12/2026 | 20/34; 14 trang không ghi địa chỉ ở chân trang hoặc từ chối truy cập; nạp bằng `scripts/import_thue_tinh.py` |
| `20-lang-son/ubnd-lang-son-2025.csv` | Trụ sở Đảng ủy, UBND 65 xã, phường do UBND tỉnh Lạng Sơn thông báo (báo Tuổi Trẻ, 6/7/2025) | Đủ 65 dòng; chỉ chép cột UBND |
| `38-thanh-hoa/ca-tinh-thanh-hoa-2025.csv` | Thông báo địa điểm trụ sở các đơn vị Công an tỉnh Thanh Hóa (trang conganthanhhoa.gov.vn, 29/6/2025) | Chỉ có trụ sở Công an tỉnh; danh sách 166 Công an xã, phường nằm trong ảnh, chưa chép |
| `38-thanh-hoa/ca-thanh-hoa-166-2025.csv` | Trụ sở, số điện thoại trực ban 166 Công an phường, xã do Công an tỉnh Thanh Hóa công bố (đăng trên dbndthanhhoa.gov.vn, 29/6/2025) | Chép tay từ 15 ảnh, đủ 166 dòng; Triệu Sơn chưa nạp vì địa chỉ còn ghi thị trấn cũ |
| `56-khanh-hoa/ca-khanh-hoa-64-2025.csv` | Trụ sở chính, số điện thoại 64 Công an phường, xã do Công an tỉnh Khánh Hòa công bố (đăng trên daibieunhandan.vn, 2/7/2025) | Chép tay từ 14 ảnh; văn bản không ghi tên xã, phường trong địa chỉ; 4 xã chưa có số điện thoại |
| `00-ca-nuoc/qd-2334-2025-ma-buu-chinh.csv` | Danh mục mã bưu chính 3.321 phường, xã, đặc khu kèm Quyết định 2334/QĐ-BKHCN ngày 24/8/2025 (Cổng thông tin Bộ KH&CN) | Chép theo từng tỉnh, giữ nguyên cách viết tên trong văn bản; đối chiếu đủ 3.321 tên với danh mục của Cục Thống kê |
| `92-can-tho/ttpvhcc-can-tho-2025.csv` | Danh sách Trung tâm Phục vụ hành chính công trên địa bàn thành phố Cần Thơ (từ 1/7/2025): trung tâm thành phố, 2 điểm tiếp nhận, 103 trung tâm cấp xã, có thư điện tử | Chép đủ 106 dòng; thư điện tử phường Phú Lợi viết sai mẫu nên chưa ghi |
| `40-nghe-an/ttpvhcc-nghe-an-2025.csv` | Địa chỉ và số điện thoại Trung tâm Phục vụ hành chính công tỉnh và 130 xã, phường Nghệ An (kèm Thông báo 513 ngày 28/6/2025) | Chỉ lấy số ở cột điện thoại đầu; phần "trụ sở UBND xã cũ" chuyển vào ghi chú |
| `31-hai-phong/ttpvhcc-hai-phong-2025.csv` | Danh sách địa chỉ Trung tâm Phục vụ hành chính công thành phố và cấp xã Hải Phòng (UBND thành phố, 6/2025) | Văn bản lặp 3 đơn vị và thiếu Vĩnh Lại, Ninh Giang, Hưng Đạo |
| `96-ca-mau/ttpvhcc-ca-mau-2025.csv` | Danh sách địa chỉ Trung tâm Phục vụ hành chính công cấp tỉnh và 64 xã, phường Cà Mau (UBND tỉnh, 6/2025) | 8 dòng còn ghi xã, huyện, thị trấn cũ nên chưa nạp |
| `20-lang-son/ttpvhcc-lang-son-2025.csv` | Địa chỉ, số điện thoại Trung tâm Phục vụ hành chính công tỉnh và 65 xã, phường Lạng Sơn (Báo Lạng Sơn đăng 30/6/2025) | 2 dòng còn ghi thị trấn cũ nên chưa nạp |
| `80-tay-ninh/ttpvhcc-tay-ninh-2025.csv` | Địa chỉ Trung tâm hành chính công tỉnh Tây Ninh (2 trụ sở) và 96 xã, phường (Báo Tây Ninh đăng 30/6/2025) | Gò Dầu còn ghi thị trấn cũ nên chưa nạp |
| `68-lam-dong/ttpvhcc-lam-dong-2025.csv` | Địa chỉ, số điện thoại Trung tâm Phục vụ hành chính công 124 xã, phường, đặc khu Lâm Đồng (thông báo của UBND tỉnh, Báo Lâm Đồng đăng 4/7/2025) | Không có trung tâm cấp tỉnh trong bài |
| `51-quang-ngai/ttpvhcc-quang-ngai-391-2025.csv` | Thông báo 391/TB-UBND của Chủ tịch UBND tỉnh Quảng Ngãi: địa điểm, số điện thoại Trung tâm Phục vụ hành chính công tỉnh và 96 xã, phường, đặc khu (cổng tỉnh đăng 2/7/2025) | Đủ 96 đơn vị |
| `22-quang-ninh/ttpvhcc-quang-ninh-152-2025.csv` | Thông báo 152/TB-UBND ngày 27/6/2025 của UBND tỉnh Quảng Ninh: trụ sở Trung tâm Phục vụ hành chính công tỉnh và 54 xã, phường, đặc khu (chép từ ảnh báo tỉnh đăng) | Đầm Hà còn ghi thị trấn cũ nên chưa nạp |
| `15-lao-cai/ttpvhcc-tinh-lao-cai-2025.csv` | 2 cơ sở Trung tâm Phục vụ hành chính công tỉnh Lào Cai, có giờ làm việc (Báo Lào Cai 30/6/2025) | Chưa có cấp xã |
| `56-khanh-hoa/ttpvhcc-tinh-khanh-hoa-2025.csv` | 2 cơ sở Trung tâm Phục vụ hành chính công tỉnh Khánh Hòa (thông báo của Văn phòng UBND tỉnh, Báo Khánh Hòa 5/7/2025) | Chưa có cấp xã |
| `86-vinh-long/ttpvhcc-tinh-vinh-long-2026.csv` | Trụ sở mới của Trung tâm Phục vụ hành chính công tỉnh Vĩnh Long từ 12/1/2026 (Báo Vĩnh Long 9/1/2026) | Chưa có cấp xã |
