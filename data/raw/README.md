# Bản chép nguyên văn

Bản chép **giữ nguyên chữ** của văn bản nguồn, kể cả lỗi chính tả và viết tắt, để ai cũng đối
chiếu lại được từng ô. Mỗi tỉnh một thư mục `<mã>-<tên>/`; `00-ca-nuoc/` và `thue/` là nguồn
toàn quốc.

Script nạp vào `data/units/` hoặc `data/offices/`:

| Bản chép | Script |
|---|---|
| Bảng trụ sở cơ quan theo tỉnh | `scripts/import_office_table.py`; danh sách bảng, nguồn và tên cột riêng nằm ở `TABLES` |
| `thue/` | `scripts/import_thue.py` |
| `chan-trang/` (chân trang trang chính thức: Công an tỉnh, UBND tỉnh) | `scripts/import_chan_trang.py` |
| `trang-xa/` (chân trang trang thông tin điện tử của từng xã: UBND xã) | `scripts/import_chan_trang.py` |
| `co-so/` (bệnh viện, trung tâm y tế, trạm y tế, trường học công lập; chép từ trang của từng cơ sở hoặc văn bản) | `scripts/import_co_so.py` |
| `00-ca-nuoc/nso-1027-2025-phu-luc-I.txt` (danh mục xã) | `scripts/import_units_pdf.py` |
| `00-ca-nuoc/qd-2334-2025-ma-buu-chinh.csv` (mã bưu chính) | `scripts/import_postal_codes.py` |

Văn bản gốc, ngày đăng và phần đã chép của từng bản: cột `title`, `url`, `notes` trong
[`data/sources.csv`](../sources.csv). Dòng nào địa chỉ còn theo địa giới cũ thì script không nạp
và in ra khi chạy.
