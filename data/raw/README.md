# Bản chép nguyên văn

Mỗi thư mục con `<mã tỉnh>-<tên>/` chứa bản chép **giữ nguyên chữ** của văn bản nguồn
(kể cả lỗi chính tả, viết tắt), cùng một script `scripts/import_*.py` chuyển sang
`data/offices/`. Nhờ vậy ai cũng đối chiếu lại được từng ô với văn bản gốc.

| Thư mục | Văn bản | Trạng thái |
|---|---|---|
| `00-ca-nuoc/nso-1027-2025-phu-luc-I.txt` | Phụ lục I kèm Công văn 1027/CTK-CSCL ngày 25/6/2025 của Cục Thống kê | Đủ 3.321 dòng; nạp vào `data/units/base/` bằng `scripts/import_units_pdf.py` |
| `01-ha-noi/729-TB-UBND-2025.csv` | Thông báo 729/TB-UBND ngày 25/6/2025 của UBND TP Hà Nội | Đã chép STT 1–85 / 126; nạp bằng `scripts/import_hanoi_729.py` |
