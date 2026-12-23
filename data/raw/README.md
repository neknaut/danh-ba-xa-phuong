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
