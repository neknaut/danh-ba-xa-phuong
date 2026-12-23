# Danh bạ cơ quan công Việt Nam (địa chính 2 cấp)

[English](README.en.md)

Từ 1/7/2025 Việt Nam còn **34 tỉnh, thành phố** và khoảng **3.321 xã, phường, đặc khu**,
bỏ cấp huyện. Địa chỉ, số điện thoại, giờ làm việc của UBND, trung tâm phục vụ hành chính
công, công an, trạm y tế ở các đơn vị mới đang nằm rải rác trong thông báo, file PDF và ảnh
chụp của từng tỉnh. Dự án gom chúng về **một bộ dữ liệu mở, theo mã số nhà nước, ghi nguồn
cho từng ô**, tự thu thập từ văn bản và trang công khai của cơ quan nhà nước.

> **Trạng thái:** đủ danh mục 34 tỉnh, thành phố và 3.321 xã, phường, đặc khu kèm mã số
> chính thức. Cơ quan: mới có trụ sở UBND 85/126 phường, xã của Hà Nội.
> Độ phủ từng tỉnh, từng loại cơ quan: [COVERAGE.md](COVERAGE.md).

## Phạm vi

Chỉ các đơn vị theo địa chính mới và cơ quan công của chúng:

| Cấp | Cơ quan (`office_type`) |
|---|---|
| Tỉnh, thành phố | `ubnd` UBND · `hcc` Trung tâm phục vụ hành chính công · `diem_tiep_nhan` điểm tiếp nhận hồ sơ · `cong_an` Công an tỉnh/thành phố · `khac` cơ quan hành chính công khác |
| Xã, phường, đặc khu | `ubnd` · `hcc` · `diem_tiep_nhan` (trụ sở cũ còn nhận hồ sơ) · `cong_an` · `tram_y_te` Trạm y tế · `khac` |

Địa chỉ ghi theo địa chính 2 cấp: `<số nhà, đường, thôn/tổ>, <xã/phường>, <tỉnh/thành phố>`.
Công cụ kiểm tra từ chối địa chỉ còn "quận", "huyện", "thị xã", "thị trấn".

## Dữ liệu

| File | Nội dung |
|---|---|
| `data/reference/provinces.csv` | 34 tỉnh, thành phố (6 thành phố, 28 tỉnh), mã theo Quyết định 19/2025/QĐ-TTg |
| `data/reference/units.csv` | 3.321 xã, phường, đặc khu (2.621 xã, 687 phường, 13 đặc khu): mã, tên, loại, mã tỉnh; cột mã bưu chính chưa có dữ liệu |
| `data/sources.csv` | Sổ nguồn: mỗi văn bản/trang một dòng, có số hiệu, ngày, đường dẫn |
| `data/offices/<mã tỉnh>-<tên>.csv` | Cơ quan của từng tỉnh |
| `data/raw/` | Bản chép nguyên văn văn bản nguồn |
| `dist/offices.json`, `dist/offices.csv` | Toàn bộ cơ quan đã gộp, có `address_full` và nguồn từng cột |
| `dist/directory.json` | Tỉnh → cơ quan cấp tỉnh, xã → cơ quan cấp xã |
| `schema/office.schema.json` | JSON Schema của một bản ghi trong `dist/offices.json` |
| `datapackage.json` | Mô tả theo chuẩn [Frictionless Data](https://specs.frictionlessdata.io/) |

### Các cột của một cơ quan (`data/offices/*.csv`)

| Cột | Ý nghĩa |
|---|---|
| `office_id` | `<mã xã hoặc mã tỉnh>-<loại>-<số>`, ví dụ `00004-ubnd-1`, `01-cong_an-1` |
| `level` | `tinh` hoặc `xa` |
| `province_code`, `unit_code`, `unit_name` | Mã tỉnh; mã và tên xã (để trống với cơ quan cấp tỉnh) |
| `office_type` | Xem bảng phạm vi |
| `name` | Tên cơ quan như nguồn ghi |
| `address` | Địa chỉ như nguồn ghi |
| `latitude`, `longitude` | Toạ độ WGS84, tối đa 6 chữ số thập phân |
| `phone`, `email` | Nhiều giá trị cách nhau bằng `;` |
| `website`, `facebook`, `zalo` | Trang chính thức (https) |
| `working_hours` | Giờ làm việc |
| `reception_schedule` | Lịch tiếp công dân |
| `source_id` | Khoá sang `data/sources.csv` |
| `checked_date` | Ngày đối chiếu gần nhất |
| `verification` | `transcribed` (mới chép), `checked` (đã đối chiếu), `stale_suspected` (nghi đã đổi) |
| `notes` | Ghi chú |

**Nguồn cho từng ô:** một cơ quan có thể có nhiều dòng cùng `office_id`, mỗi dòng từ một
nguồn (ví dụ địa chỉ từ thông báo của tỉnh, số điện thoại từ trang của xã). `build.py` gộp
lại và ghi nguồn, ngày đối chiếu của từng cột vào `provenance`. Hai nguồn mâu thuẫn là lỗi,
trừ khi một dòng được đánh dấu `stale_suspected`.

Ô trống nghĩa là **chưa có nguồn**, không phải "không có". Dự án không điền giá trị đoán.

## Dùng

```bash
python scripts/build.py                 # kiểm tra và tạo dist/
python scripts/lookup.py "Ba Đình"      # tra cơ quan của một phường
python scripts/lookup.py "Hà Nội" --tinh
```

Thông tin hành chính thay đổi thường xuyên. Trước khi đến làm thủ tục, hãy gọi điện hoặc
kiểm tra trên Cổng dịch vụ công quốc gia.

## Đóng góp

[Báo nguồn mới](../../issues/new?template=them-nguon.yml) ·
[Báo thông tin sai](../../issues/new?template=bao-sai.yml) ·
[Hướng dẫn nhập dữ liệu](CONTRIBUTING.md) · [Nguồn đã biết, chưa chép](docs/nguon-da-biet.md)

Chỉ cần Python 3.9+, không cài thêm thư viện.

## Giấy phép

- Mã nguồn: [MIT](LICENSE)
- Dữ liệu: [CC BY 4.0](LICENSE-DATA.md)

Nội dung gốc là văn bản hành chính của cơ quan nhà nước, không thuộc đối tượng bảo hộ quyền
tác giả theo Điều 15 Luật Sở hữu trí tuệ. Dự án không liên kết với cơ quan nhà nước nào.
