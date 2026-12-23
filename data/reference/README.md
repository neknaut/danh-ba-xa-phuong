# Danh mục đơn vị hành chính (địa chính 2 cấp)

Thư mục này chứa danh mục **tỉnh, thành phố** và **xã, phường, đặc khu** theo địa chính
mới từ 1/7/2025 (không còn cấp huyện). Dự án tự thu thập từ văn bản nhà nước, không
dùng lại bộ dữ liệu của bên thứ ba.

| File | Nội dung | Nguồn chính thức |
|---|---|---|
| `provinces.csv` | 34 tỉnh, thành phố: mã 2 chữ số, tên | Quyết định 19/2025/QĐ-TTg (Bảng danh mục và mã số các đơn vị hành chính Việt Nam) và các nghị quyết điều chỉnh sau đó |
| `units.csv` | Xã, phường, đặc khu: mã 5 chữ số, tên, loại, mã tỉnh, mã bưu chính | Phụ lục I kèm Công văn 1027/CTK-CSCL ngày 25/6/2025 của Cục Thống kê; mã bưu chính theo văn bản của Bộ Khoa học và Công nghệ (ghi ở `postal_source_id`) |

> **Trạng thái (23/12/2026):** `provinces.csv` có đủ 34 dòng; `units.csv` có đủ 3.321 dòng
> (2.621 xã, 687 phường, 13 đặc khu), nạp từ bản chép văn bản của Phụ lục I lưu ở
> `data/raw/00-ca-nuoc/nso-1027-2025-phu-luc-I.txt`. Cột `postal_code` chưa có dữ liệu.
> Danh mục theo văn bản tháng 6/2025; các điều chỉnh địa giới sau đó chưa được cập nhật.

## Tạo lại `units.csv` từ file PDF của Cục Thống kê

1. Tải PDF: https://www.nso.gov.vn/wp-content/uploads/2025/06/Danh-sach-va-ma-so-cac-don-vi-hanh-chinh-cap-xa.pdf
2. Cài `pdftotext` (Ubuntu: `sudo apt install poppler-utils`, macOS: `brew install poppler`).
3. Chạy:
   ```bash
   python scripts/import_units_pdf.py Danh-sach-va-ma-so-cac-don-vi-hanh-chinh-cap-xa.pdf
   ```
   Script báo số đơn vị đọc được, dòng nào không tách được cột, và tỉnh nào chưa có mã.

## `provinces.csv`

Phụ lục của Cục Thống kê không có mã tỉnh, nên mã tỉnh lấy theo Quyết định 19/2025/QĐ-TTg
(`qd-19-2025` trong `data/sources.csv`, ghi rõ cách đã đối chiếu). Tên 34 tỉnh khớp với
Nghị quyết 202/2025/QH15 và với cột tỉnh của phụ lục Cục Thống kê.

Sau khi sắp xếp, không còn thành phố trực thuộc tỉnh. Nơi đặt trụ sở UBND tỉnh được ghi như
một cơ quan cấp tỉnh (`level=tinh`, `office_type=ubnd`) trong `data/offices/`, kèm phường nơi đặt
trụ sở khi có nguồn.

## Khi địa giới thay đổi

Mỗi nghị quyết điều chỉnh của Uỷ ban Thường vụ Quốc hội: sửa dòng tương ứng trong
`units.csv`, đổi `source_id` sang nghị quyết mới (khai báo trong `data/sources.csv`),
rồi chạy `python scripts/validate.py` để thấy các cơ quan bị ảnh hưởng.
