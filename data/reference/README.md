# Danh mục đơn vị hành chính (địa chính 2 cấp)

Thư mục này chứa danh mục **tỉnh, thành phố** và **xã, phường, đặc khu** theo địa chính
mới từ 1/7/2025 (không còn cấp huyện). Dự án tự thu thập từ văn bản nhà nước, không
dùng lại bộ dữ liệu của bên thứ ba.

| File | Nội dung | Nguồn chính thức |
|---|---|---|
| `provinces.csv` | 34 tỉnh, thành phố: mã 2 chữ số, tên | Quyết định 19/2025/QĐ-TTg (Bảng danh mục và mã số các đơn vị hành chính Việt Nam) và các nghị quyết điều chỉnh sau đó |
| `units.csv` | Xã, phường, đặc khu: mã 5 chữ số, tên, loại, mã tỉnh, mã bưu chính | Phụ lục I kèm Công văn 1027/CTK-CSCL ngày 25/6/2025 của Cục Thống kê; mã bưu chính theo văn bản của Bộ Khoa học và Công nghệ (ghi ở `postal_source_id`) |

> **Trạng thái (23/12/2026):** hai file trên **chưa có trong repo**. Môi trường dùng để dựng
> repo không tải được file từ trang của Cục Thống kê. Chạy các bước dưới đây trên máy của bạn.

## Tạo `units.csv` từ file PDF của Cục Thống kê

1. Tải PDF: https://www.nso.gov.vn/wp-content/uploads/2025/06/Danh-sach-va-ma-so-cac-don-vi-hanh-chinh-cap-xa.pdf
2. Cài `pdftotext` (Ubuntu: `sudo apt install poppler-utils`, macOS: `brew install poppler`).
3. Chạy:
   ```bash
   python scripts/import_units_pdf.py Danh-sach-va-ma-so-cac-don-vi-hanh-chinh-cap-xa.pdf
   ```
   Script báo số đơn vị đọc được, dòng nào không tách được cột, và tỉnh nào chưa có mã.

## Tạo `provinces.csv`

Phụ lục của Cục Thống kê không có mã tỉnh. Nhập 34 dòng theo Quyết định 19/2025/QĐ-TTg:

```csv
province_code,province_name,province_full_name,source_id
01,Hà Nội,Thành phố Hà Nội,qd-19-2025
...
```

Khai báo `qd-19-2025` trong `data/sources.csv`, rồi chạy lại `import_units_pdf.py` để gán mã tỉnh.

## Khi địa giới thay đổi

Mỗi nghị quyết điều chỉnh của Uỷ ban Thường vụ Quốc hội: sửa dòng tương ứng trong
`units.csv`, đổi `source_id` sang nghị quyết mới (khai báo trong `data/sources.csv`),
rồi chạy `python scripts/validate.py` để thấy các cơ quan bị ảnh hưởng.
