# Hướng dẫn đóng góp

## Nguyên tắc

1. **Chỉ chép, không đoán.** Ô nào nguồn không ghi thì để trống.
2. **Chỉ nguồn nhà nước.** Văn bản, trang `.gov.vn`, trang mạng xã hội chính thức của cơ quan,
   hoặc báo chí đăng lại có ghi số hiệu văn bản gốc. Không chép từ bộ dữ liệu, trang tổng hợp
   của bên thứ ba.
3. **Khai báo nguồn một lần** trong `data/sources.csv`, mỗi dòng cơ quan trỏ tới bằng `source_id`.
4. **Địa chính 2 cấp.** Địa chỉ dạng `<số nhà, đường, thôn/tổ>, <xã/phường>, <tỉnh/thành phố>`,
   không còn quận, huyện, thị xã, thị trấn. Nếu văn bản vẫn ghi địa chỉ cũ, chép bản cũ vào
   `data/raw/`, còn ở `data/offices/` ghi địa chỉ mới mà văn bản nêu.
5. **Không đưa thông tin cá nhân** (tên, số riêng của cán bộ). Chỉ số máy cơ quan, đường dây
   nóng, số trực ban.

## Các bước

```bash
git clone https://github.com/neknaut/danh-ba-co-quan-cong-vn
cd danh-ba-co-quan-cong-vn
python scripts/new_province.py 40 hcc tram_y_te   # tạo templates/40-nghe-an.csv
```

1. Thêm nguồn vào `data/sources.csv`:
   `source_id` chữ thường không dấu (ví dụ `na-513-2025`), `kind` (`official_document`,
   `government_page`, `news_reprint`, `official_social`, `field_check`, `map`), số hiệu,
   ngày ban hành, tiêu đề, đường dẫn, ngày bạn đọc.
2. Mở file mẫu bằng LibreOffice/Excel, điền theo nguồn, lưu dạng **CSV UTF-8**. Xoá dòng trống.
3. Chuyển vào `data/offices/<mã>-<tên>.csv` (nối thêm nếu file đã có).
4. Nên lưu bản chép nguyên văn vào `data/raw/<mã>-<tên>/` kèm script `scripts/import_*.py`,
   như `scripts/import_hanoi_729.py`.
5. Chạy và mở pull request:
   ```bash
   python scripts/validate.py
   python -m unittest discover -s tests
   python scripts/build.py
   ```

## Thêm thông tin từ nguồn khác cho cơ quan đã có

Thêm **dòng mới cùng `office_id`**, chỉ điền các cột mới và `source_id` của nguồn mới.
Ví dụ dòng 1 có địa chỉ từ thông báo của tỉnh, dòng 2 có số điện thoại từ trang của xã,
dòng 3 có toạ độ (`source_id` loại `map`, ghi rõ bản đồ đã dùng trong `sources.csv`).
`build.py` gộp lại và giữ nguồn của từng cột.

## Khi thông tin thay đổi

- Có nguồn mới: thêm dòng mới với nguồn mới, đổi dòng cũ sang `verification=stale_suspected`.
- Chưa có nguồn mới nhưng thấy sai: đổi sang `stale_suspected`, ghi lý do ở `notes`, mở issue.
- Đã đối chiếu lại thấy vẫn đúng: đổi sang `checked`, cập nhật `checked_date`.

## Nhiều trụ sở trong một xã

Mỗi trụ sở một `office_id`: `00004-diem_tiep_nhan-1`, `00004-diem_tiep_nhan-2`...
Nếu UBND và Đảng ủy dùng chung trụ sở, ghi `notes = Trụ sở chung Đảng ủy - UBND`.
Dự án không thu thập trụ sở Đảng ủy riêng.
