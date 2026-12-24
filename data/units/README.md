# Danh mục đơn vị hành chính (địa chính 2 cấp)

Tỉnh, thành phố trực thuộc trung ương và xã, phường, đặc khu theo mô hình 2 cấp từ 1/7/2025
(không còn cấp huyện). Mọi dòng lấy từ văn bản nhà nước, ghi nguồn bằng `source_id`
(xem `data/sources.csv`).

| File | Nội dung |
|---|---|
| `base/provinces-2025-07-01.csv` | 34 tỉnh, thành phố ngày 1/7/2025, mã theo Quyết định 19/2025/QĐ-TTg |
| `base/communes-2025-07-01.csv` | 3.321 xã, phường, đặc khu ngày 1/7/2025 (2.621 xã, 687 phường, 13 đặc khu), từ Phụ lục I kèm Công văn 1027/CTK-CSCL ngày 25/6/2025 của Cục Thống kê |
| `changes.csv` | Nhật ký thay đổi sau 1/7/2025, mỗi dòng một cột thay đổi, có số hiệu nghị quyết |
| `postal-codes.csv` | Mã bưu chính 5 chữ số của từng xã theo Quyết định 2334/QĐ-BKHCN, điền cột `postal_code` của `communes.csv` |
| `islands.csv` | Đơn vị cấp xã ở hải đảo (21 đơn vị theo Công văn 10996/BNV-CQĐP ngày 21/11/2025), điền cột `is_island` của `communes.csv` |
| `village-counts.csv` | Số thôn, tổ dân phố từng xã trước (`count_before`) và sau (`count_after`) sắp xếp theo Nghị định 185/2026/NĐ-CP. Có 842 đơn vị cấp xã, gồm đủ Điện Biên, Lai Châu, Sơn La, Hải Phòng, Hà Tĩnh, Thanh Hóa, Tây Ninh, Vĩnh Long và một phần Cao Bằng, Phú Thọ, Quảng Trị, Đồng Tháp, Lâm Đồng, Đắk Lắk. Số 0 của Cồn Cỏ có căn cứ tại phụ lục Quyết định 3972/QĐ-UBND, trang 24. Với phụ lục chuyên đề, chỉ ghi tổng từng xã khi phạm vi và số dòng đã được đối chiếu. Để trống số trước sắp xếp khi nguồn chỉ nêu số sau sắp xếp |
| `village-counts-provinces.csv` | Tổng thôn, tổ dân phố của tỉnh trước và sau sắp xếp. `status`: `done` (nguồn ghi đã hoàn thành) hoặc `plan` (theo phương án, chưa có tin hoàn thành); `as_of`: ngày của nguồn. Cả nước: 89.589 xuống 48.078 (họp báo Chính phủ tháng 7/2026). Tỉnh nào có đủ số từng xã thì tổng các xã phải bằng tổng tỉnh |
| `villages.csv` | Tên từng thôn, tổ dân phố sau sắp xếp: `village_type` (`thon`, `to_dan_pho`, `ap`, `khom`, `ban`... xem `VILLAGE_TYPES` trong `scripts/common.py`), `village_name` (không kèm chữ loại), `formed_from` (thôn, tổ dân phố cũ hợp thành, cách nhau bằng `;`, ghi "một phần" hoặc "phần còn lại" như văn bản; ghi `giữ nguyên` nếu không sắp xếp; để trống nếu nguồn không ghi). Ưu tiên nghị quyết, quyết định và phụ lục có tên từng đơn vị, thông báo của xã hoặc bản đăng lại ghi rõ văn bản. Xem nguồn từng dòng trong `data/sources.csv`. Xã có trong `village-counts.csv` thì số dòng phải bằng `count_after`. Đối chiếu tiến độ tại [audit.csv](../villages/audit.csv) |
| `provinces.csv` | **Danh mục tỉnh hiện hành** (sinh tự động từ base + changes) |
| `communes.csv` | **Danh mục xã hiện hành** (sinh tự động từ base + changes) |

Lịch sử thay đổi dễ đọc: [docs/lich-su-thay-doi.md](../../docs/lich-su-thay-doi.md).

## Các cột

`provinces.csv`: `province_code`, `province_name`, `province_full_name`, `province_type`
(`Tỉnh` / `Thành phố`), `name_en`, `full_name_en`, `source_id`, `updated_by` (mã thay đổi gần nhất).

`communes.csv`: `unit_code`, `unit_name`, `unit_full_name`, `unit_type` (`Xã` / `Phường` /
`Đặc khu`), `province_code`, `name_en`, `full_name_en`, `postal_code`, `postal_source_id`,
`source_id`, `updated_by`.

- **Tên tiếng Anh** (`name_en`, `full_name_en`) là tên phiên âm bỏ dấu kèm loại đơn vị
  (`Commune`, `Ward`, `Special Zone`, `Province`, `City`), do script sinh ra, **không phải tên
  chính thức**.
- **Mã bưu chính** (`postal_code`) lấy từ `postal-codes.csv`, do `scripts/import_postal_codes.py`
  sinh từ bản chép danh mục kèm Quyết định 2334/QĐ-BKHCN ngày 24/8/2025
  (`data/raw/00-ca-nuoc/qd-2334-2025-ma-buu-chinh.csv`). Còn trống 2 xã vì văn bản ghi lỗi:
  Tam Dương Bắc (Phú Thọ) mã 6 chữ số; một dòng ở Hải Phòng ghi #VALUE! thay cho tên Nghi Dương.
- **Ranh giới, toạ độ, diện tích** chưa có: chưa tìm được nguồn bản đồ chính thức vừa tải
  được vừa cho phép phân phối lại.

## Tình trạng (23/12/2026)

- Đủ 34 tỉnh, thành phố (26 tỉnh, 8 thành phố) và 3.321 xã, phường, đặc khu
  (2.599 xã, 709 phường, 13 đặc khu) sau khi áp 4 nghị quyết năm 2026.
- `changes.csv` mới ghi các nghị quyết đã tìm thấy; có thể còn nghị quyết điều chỉnh khác chưa ghi.
- Khi một xã đổi loại (xã thành phường), danh mục giữ nguyên mã số; cần đối chiếu nếu Cục
  Thống kê cấp mã mới.

## Thêm một thay đổi

1. Khai báo nghị quyết trong `data/sources.csv`.
2. Thêm dòng vào `changes.csv`: `change_id` (ví dụ `2026-09-20-bac-ninh-phuong`),
   `effective_date`, `level` (`tinh`/`xa`), `code`, `field`, `old_value`, `new_value`,
   `source_id`. Mỗi cột đổi một dòng. Script kiểm tra `old_value` phải khớp giá trị hiện có.
3. Chạy `python scripts/apply_changes.py` rồi `python scripts/build.py`.

Thay đổi chưa đến ngày hiệu lực được ghi sẵn nhưng chỉ được áp khi đến ngày.
Xem danh mục tại một ngày: `python scripts/apply_changes.py --as-of 2026-06-30`
(sẽ ghi đè file hiện hành; chạy lại không kèm `--as-of` để trả về hôm nay).

## Tạo lại danh mục gốc từ PDF của Cục Thống kê

```bash
# PDF: https://www.nso.gov.vn/wp-content/uploads/2025/06/Danh-sach-va-ma-so-cac-don-vi-hanh-chinh-cap-xa.pdf
python scripts/import_units_pdf.py Danh-sach-va-ma-so-cac-don-vi-hanh-chinh-cap-xa.pdf
# hoặc từ bản chép văn bản đã lưu trong repo:
python scripts/import_units_pdf.py data/raw/00-ca-nuoc/nso-1027-2025-phu-luc-I.txt
python scripts/apply_changes.py
```

Cần `pdftotext` (gói poppler-utils) khi đọc PDF.
