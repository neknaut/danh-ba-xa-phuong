# Bản chép nguyên văn

Mỗi thư mục con `<mã tỉnh>-<tên>/` chứa bản chép **giữ nguyên chữ** của văn bản nguồn
(kể cả lỗi chính tả, viết tắt), cùng một script `scripts/import_*.py` chuyển sang
`data/offices/`. Nhờ vậy ai cũng đối chiếu lại được từng ô với văn bản gốc.

| Thư mục | Văn bản | Trạng thái |
|---|---|---|
| `01-ha-noi/729-TB-UBND-2025.csv` | Thông báo 729/TB-UBND ngày 25/6/2025 của UBND TP Hà Nội | Đã chép STT 1–85 / 126. Chờ `units.csv` để gán mã xã (`scripts/import_hanoi_729.py`) |
