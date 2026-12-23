# Hướng dẫn đóng góp

[English](CONTRIBUTING.en.md)

Cảm ơn bạn! Có ba cách đóng góp, từ dễ đến khó:

1. **Mở issue** (không cần biết code): [báo thông tin sai](../../issues/new?template=bao-sai.yml),
   [thêm cơ quan còn thiếu](../../issues/new?template=them-co-quan.yml),
   [báo nguồn mới](../../issues/new?template=them-nguon.yml).
2. **Sửa trực tiếp trên GitHub** một file CSV rồi gửi pull request (mục [Sửa trên web](#sửa-trên-web)).
3. **Sửa trên máy** và chạy công cụ kiểm tra trước khi gửi (mục [Sửa trên máy](#sửa-trên-máy)).

## Nguyên tắc

1. **Chỉ chép, không đoán.** Ô nào nguồn không ghi thì để trống.
2. **Chỉ nguồn nhà nước:** văn bản, trang `.gov.vn`, trang mạng xã hội chính thức của cơ quan,
   báo chí đăng lại có ghi số hiệu văn bản gốc, hoặc bạn xác nhận trực tiếp (gọi điện, đến tận
   nơi). Không chép từ bộ dữ liệu hay trang tổng hợp của bên thứ ba.
3. **Mỗi dòng có nguồn.** Khai báo nguồn một lần trong `data/sources.csv`, mỗi dòng dữ liệu trỏ
   tới bằng `source_id`, kèm `checked_date` là ngày bạn đối chiếu.
4. **Địa chính 2 cấp.** Địa chỉ dạng `<số nhà, đường, thôn/tổ>, <xã/phường>, <tỉnh/thành phố>`,
   không còn quận, huyện, thị xã, thị trấn.
5. **Không đưa thông tin cá nhân.** Chỉ số máy cơ quan, đường dây nóng, số trực ban; không ghi
   tên hay số riêng của cán bộ.
6. **Một pull request, một tỉnh, một nguồn** khi có thể, để dễ duyệt.

## File nào sửa được bằng tay

| File | Sửa bằng tay? |
|---|---|
| `data/sources.csv` | Có: thêm nguồn mới |
| `data/offices/<mã>-<tên>.csv` | Có: thêm, sửa cơ quan |
| `data/units/changes.csv` | Có: thêm nghị quyết điều chỉnh địa giới |
| `data/raw/` | Có: bản chép nguyên văn văn bản |
| `data/units/provinces.csv`, `communes.csv`, `dist/`, `COVERAGE.md`, `docs/lich-su-thay-doi.md` | **Không**: sinh tự động bởi script |
| `data/units/base/` | Không: danh mục gốc 1/7/2025 |
| `boundaries/` (trừ `LICENSE`, `README.md`) | **Không**: sinh bởi `scripts/build_boundaries.py` từ file OSM, xem [boundaries/README.md](boundaries/README.md). Ranh giới sai thì sửa trên OpenStreetMap rồi tạo lại |
| `site/` | Có: mã trang xem. Chạy `node --test tests/js/*.test.mjs` trước khi gửi |

## Sửa trên web

1. Mở file cần sửa, ví dụ `data/offices/01-ha-noi.csv`, bấm biểu tượng bút chì (Edit).
   GitHub tự tạo bản fork cho bạn.
2. Nếu dùng nguồn mới, sửa thêm `data/sources.csv` (thêm một dòng, xem [Khai báo nguồn](#khai-báo-nguồn)).
3. Bấm **Commit changes** → **Propose changes** → **Create pull request**, điền mẫu.
4. Kiểm tra tự động sẽ chạy. Nếu báo lỗi, bấm vào **Details** để xem dòng nào sai, sửa tiếp
   trên cùng nhánh. Các file sinh tự động (`dist/`, `COVERAGE.md`) người duyệt sẽ cập nhật,
   bạn không cần sửa.

## Sửa trên máy

Chỉ cần Python 3.9 trở lên.

```bash
# 1. Fork repo trên GitHub, rồi:
git clone https://github.com/<tài-khoản-của-bạn>/vietnam-administrative-database
cd vietnam-administrative-database
git checkout -b them-hcc-nghe-an

# 2. Tạo file mẫu cho tỉnh (mã tỉnh xem trong data/units/provinces.csv)
python scripts/new_province.py 40 hcc tram_y_te     # ra templates/40-nghe-an.csv

# 3. Điền dữ liệu (LibreOffice/Excel, lưu CSV UTF-8), xoá dòng trống,
#    chuyển vào data/offices/40-nghe-an.csv (nối thêm nếu file đã có)

# 4. Kiểm tra và sinh lại bản gộp
python scripts/validate.py
python -m unittest discover -s tests
python scripts/build.py

# 5. Gửi
git add data/ dist/ COVERAGE.md
git commit -m "Nghệ An: trung tâm HCC theo Thông báo 513/TB-UBND"
git push origin them-hcc-nghe-an
# rồi mở pull request trên GitHub
```

## Khai báo nguồn

Thêm một dòng vào `data/sources.csv`:

| Cột | Ví dụ |
|---|---|
| `source_id` | `na-513-2025` (chữ thường không dấu, số, gạch ngang) |
| `kind` | `official_document`, `government_page`, `news_reprint`, `official_social`, `field_check`, `map` |
| `issuer` | `UBND tỉnh Nghệ An` |
| `doc_number` | `513/TB-UBND` |
| `issued_date` | `2025-06-27` |
| `title` | Trích yếu văn bản |
| `url` | Nơi đọc được (https) |
| `accessed_date` | Ngày bạn đọc |
| `notes` | Cách bạn đối chiếu, phần nào đã chép |

Với `field_check` (gọi điện, đến tận nơi), ghi ngày và cách xác nhận ở `notes`; `url` để trống.

## Các cột

Xem bảng cột ở [README](README.md#mô-tả-dữ-liệu). Một số quy tắc:

- `office_id`: `<mã xã hoặc mã tỉnh>-<loại>-<số>`. Nhiều điểm cùng loại trong một xã thì tăng số:
  `00004-diem_tiep_nhan-1`, `00004-diem_tiep_nhan-2`.
- `thue` chỉ dùng cho cấp tỉnh (Thuế tỉnh, thành phố); `tram_y_te` chỉ dùng cho cấp xã; `khac` bắt buộc ghi `name`.
- Toạ độ: tối đa 6 chữ số thập phân. Nếu lấy từ bản đồ, khai báo nguồn loại `map` và ghi tên bản đồ.
- Nếu UBND và Đảng ủy dùng chung trụ sở, ghi `notes = Trụ sở chung Đảng ủy - UBND`.
  Dự án không thu thập trụ sở Đảng ủy riêng.

## Thêm thông tin từ nguồn khác cho cơ quan đã có

Thêm **dòng mới cùng `office_id`**, chỉ điền cột mới và `source_id` của nguồn mới. Ví dụ dòng 1
có địa chỉ từ thông báo của tỉnh, dòng 2 có số điện thoại từ trang của xã. `build.py` gộp lại
và giữ nguồn của từng cột.

## Khi thông tin thay đổi

- **Có nguồn mới:** thêm dòng với nguồn mới; đổi dòng cũ sang `verification=stale_suspected`.
- **Thấy sai nhưng chưa có nguồn mới:** đổi sang `stale_suspected`, ghi lý do ở `notes`, mở issue.
- **Đối chiếu lại thấy vẫn đúng:** đổi sang `checked`, cập nhật `checked_date`.
- **Địa giới thay đổi** (nghị quyết mới): thêm vào `data/units/changes.csv`, xem
  [data/units/README.md](data/units/README.md#thêm-một-thay-đổi).

## Kiểm tra tự động

Mỗi pull request chạy:

1. Kiểm thử công cụ (`tests/`).
2. `validate.py`: đúng cột, mã xã/tỉnh có thật, loại cơ quan hợp lệ, có nguồn đã khai báo, ngày
   hợp lệ, địa chỉ 2 cấp, điện thoại/email/đường dẫn đúng dạng, không mâu thuẫn giữa nguồn.
3. `apply_changes.py`: danh mục hiện hành khớp với gốc + nhật ký thay đổi.
4. `build.py` và JSON Schema: bản gộp hợp lệ.
5. `check_package.py`: mọi tệp khai báo trong `datapackage.json` có thật và đúng cột; GeoJSON
   trong `boundaries/` đọc được, mã tỉnh, xã có thật, khớp `index.csv`; `CITATION.cff` đúng
   chuẩn (kiểm thêm bằng `cffconvert --validate`).

## Duyệt pull request

Người duyệt kiểm tra: nguồn có thật và đúng nội dung, mức `verification` phù hợp, không có thông
tin cá nhân. Sau khi gộp, nếu `dist/` chưa được sinh lại, người duyệt chạy `python scripts/build.py`.

## Phát hành (người duy trì)

1. Sửa `version` và `date-released` trong `CITATION.cff` theo ngày phát hành (`version` dạng
   `YYYY.MM.DD`), cập nhật ngày trong mục Hiện có gì của README, commit lên `main`.
2. Vào **Actions → Phát hành → Run workflow**, nhập phiên bản (ví dụ `2026.12.23`). Hoặc đẩy tag
   `v2026.12.23`.
3. Quy trình chạy lại các bước kiểm tra, đóng gói `data/` + `dist/` và `boundaries/` thành tệp
   `.zip`, kèm `SHA256SUMS.txt`, rồi tạo bản phát hành có tag `v<phiên bản>`.

Phiên bản trong `CITATION.cff` khác phiên bản nhập thì quy trình dừng, không phát hành.
