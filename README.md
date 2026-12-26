[![VietAdminData · Cơ sở dữ liệu hành chính Việt Nam](site/social.png)](https://neknaut.github.io/vietnam-administrative-database/)

# VietAdminData · Cơ sở dữ liệu hành chính Việt Nam

[![validate](https://github.com/neknaut/vietnam-administrative-database/actions/workflows/validate.yml/badge.svg)](https://github.com/neknaut/vietnam-administrative-database/actions/workflows/validate.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)
[![Boundaries: ODbL](https://img.shields.io/badge/boundaries-ODbL%201.0-lightgrey.svg)](boundaries/LICENSE)
[![Release](https://img.shields.io/github/v/release/neknaut/vietnam-administrative-database?sort=date)](https://github.com/neknaut/vietnam-administrative-database/releases/latest)

[![Tỉnh thành](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fneknaut.github.io%2Fvietnam-administrative-database%2Fapi%2Fv1%2Fhealth.json&query=%24.provinces&label=T%E1%BB%89nh%20th%C3%A0nh&color=087f78)](https://neknaut.github.io/vietnam-administrative-database/#chatluong) [![Cấp xã](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fneknaut.github.io%2Fvietnam-administrative-database%2Fapi%2Fv1%2Fhealth.json&query=%24.communes&label=C%E1%BA%A5p%20x%C3%A3&color=087f78)](https://neknaut.github.io/vietnam-administrative-database/#chatluong) [![Cơ quan](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fneknaut.github.io%2Fvietnam-administrative-database%2Fapi%2Fv1%2Fhealth.json&query=%24.offices&label=C%C6%A1%20quan&color=087f78)](https://neknaut.github.io/vietnam-administrative-database/#chatluong)

[English](README.en.md) · [Tra cứu](https://neknaut.github.io/vietnam-administrative-database/) · [Thử API](https://neknaut.github.io/vietnam-administrative-database/#api) · [Tải dữ liệu](https://neknaut.github.io/vietnam-administrative-database/#downloads) · [Độ phủ](https://neknaut.github.io/vietnam-administrative-database/#chatluong) · [Bản đồ](https://neknaut.github.io/vietnam-administrative-database/#bando)

Tra cứu địa danh, tạo danh sách chọn tỉnh và xã cho ứng dụng hoặc tìm trụ sở cơ quan. Dùng API JSON miễn phí, không cần khóa, hoặc tải dữ liệu toàn quốc để chạy trên máy.

## Dùng thử trong 30 giây

Dán vào console của trình duyệt để tra mã bưu chính `11120`. Kết quả có Phường Ba Đình, Hà Nội, mã xã `00004`. Giữ mã ở dạng chuỗi để bảo toàn số 0 đầu.

```js
const base = "https://neknaut.github.io/vietnam-administrative-database/api/v1/";
const response = await fetch(base + "postal/11120.json");
if (!response.ok) throw new Error(response.status);
console.table((await response.json()).communes);
```

<details><summary>Xem nhanh các tính năng của website</summary>

![Minh họa tra cứu VietAdminData](docs/tour.gif)

</details>

> Dự án cộng đồng. Tên thôn có nguồn `compiled_list` còn chờ xác minh. Số liệu dân số lịch sử áp dụng tại thời điểm sáp nhập. Hãy đối chiếu nguồn trước khi đến làm thủ tục.

## API

API JSON tĩnh trên GitHub Pages: chỉ `GET`, không cần khóa, có CORS, cập nhật mỗi khi `main` thay đổi.
Gốc: `https://neknaut.github.io/vietnam-administrative-database/api/v1`. Xem đủ endpoint, tham số, cấu trúc trả về và thử ngay ở
[trang tài liệu API](https://neknaut.github.io/vietnam-administrative-database/#api), hoặc dùng [`openapi.json`](https://neknaut.github.io/vietnam-administrative-database/api/v1/openapi.json) (OpenAPI 3.1).

Dropdown tỉnh → xã → cơ quan:

```js
const API = "https://neknaut.github.io/vietnam-administrative-database/api/v1";
const provinces = await (await fetch(`${API}/provinces.json`)).json();
const communes = await (await fetch(`${API}/provinces/42/communes.json`)).json();
const offices = await (await fetch(`${API}/communes/${communes[0].code}/offices.json`)).json();
```

Tệp tĩnh không nhận tham số truy vấn (`q`, `page`...): tải danh sách hoặc `search-index.json` rồi lọc phía client. Mỗi bản ghi có `links` trỏ tới tài nguyên liên quan. Giới hạn và cách tự triển khai: [docs/open-api.md](docs/open-api.md).

## Tải dữ liệu

Bảy gói hành chính dùng chung chín bảng; gói PostGIS chứa ranh giới theo ODbL. Các liên kết dưới đây là bản dựng từ `main` ([hướng dẫn nhập](docs/downloads.md)).

[Excel](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-excel.zip) | [SQLite](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-sqlite.zip) | [PostgreSQL](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-postgresql.zip) | [MySQL / MariaDB](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-mysql.zip) | [SQL Server](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-sqlserver.zip) | [MongoDB](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-mongodb.zip) | [Parquet](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-parquet.zip) | [PostGIS](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-postgis.zip)

[![Trang tải dữ liệu](docs/downloads.png)](https://neknaut.github.io/vietnam-administrative-database/#downloads)

- **Bản cố định:** [Releases](https://github.com/neknaut/vietnam-administrative-database/releases/latest), kèm `SHA256SUMS.txt`. Tám gói trên được đính kèm từ bản phát hành sau `v2026.12.23`.
- **Bản mới nhất:** đọc thẳng từ `main`, ví dụ `https://raw.githubusercontent.com/neknaut/vietnam-administrative-database/main/data/units/communes.csv`.

| Tệp | Nội dung |
|---|---|
| [`data/units/provinces.csv`](data/units/provinces.csv) | 34 tỉnh, thành phố |
| [`data/units/communes.csv`](data/units/communes.csv) | 3.321 xã, phường, đặc khu, kèm mã bưu chính |
| [`dist/offices.csv`](dist/offices.csv), [`dist/offices.json`](dist/offices.json) | Cơ quan nhà nước, có nguồn cho từng cột |
| [`data/units/villages.csv`](data/units/villages.csv) | Tên thôn, tổ dân phố; [đối chiếu theo tỉnh](data/villages/audit.csv) |
| [`data/units/postal-codes.csv`](data/units/postal-codes.csv) | Mã bưu chính, ghép với danh mục xã bằng `unit_code` |
| [`data/address_mapping/`](data/address_mapping/), [`data/demographics/`](data/demographics/) | 63 tên tỉnh cũ → 34 mã tỉnh; dân số, diện tích của 23 đơn vị hình thành theo [Nghị quyết 202/2025/QH15](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/6/202qh.signed.pdf) |
| [`boundaries/`](boundaries/README.md) | Ranh giới GeoJSON (OpenStreetMap, ODbL) |
| [`datapackage.json`](datapackage.json) | Đường dẫn và schema theo nhóm ([Frictionless Data](https://datapackage.org/)) |

Mã `province_code` (2 chữ số) và `unit_code` (5 chữ số) là mã nhà nước, dùng để ghép mọi tệp, kể cả GeoJSON.

Xuất riêng một nhóm (`units`, `offices`, `postal`, `villages`, `historical`, `address_mapping`, `demographics`, `geography`), mỗi gói có `datapackage.json` và giấy phép riêng ([cấu trúc dữ liệu](data/README.md)):

```bash
python scripts/build.py
python scripts/export_domain.py villages --out ./exports
```

## Hiện có gì

Cập nhật 26/12/2026. Chi tiết theo tỉnh: [COVERAGE.md](COVERAGE.md). Ô trống nghĩa là **chưa
có nguồn**; dự án không điền giá trị đoán.

| Phần | Tình trạng |
|---|---|
| Tỉnh, xã: mã, tên, loại, tên không dấu | ✅ 34 tỉnh (25 tỉnh, 9 thành phố); 3.321 xã (2.599 xã, 709 phường, 13 đặc khu) |
| Thay đổi địa giới sau 1/7/2025 | 🟡 4 nghị quyết năm 2026; có thể còn thiếu ([lịch sử](docs/lich-su-thay-doi.md)) |
| Mã bưu chính | 🟡 3.319/3.321 xã (Quyết định 2334/QĐ-BKHCN) |
| Đơn vị hải đảo (`is_island`) | ✅ 21 đơn vị (Công văn 10996/BNV-CQĐP) |
| Ranh giới, diện tích | 🟡 34/34 tỉnh, 3.320/3.321 xã (có quần đảo Hoàng Sa, Trường Sa) từ OpenStreetMap; hình tỉnh ghép từ hình xã; diện tích tính từ hình, không phải số chính thức |
| Tên thôn, tổ dân phố | 🟡 47.983 tên ở 3.318/3.321 đơn vị cấp xã. 18.203 dòng có nguồn ngoài bảng tổng hợp. Hà Tĩnh, Thanh Hóa và Hải Phòng không còn tên dùng nguồn tạm. Còn 29.780 dòng `compiled_list` ở 31 tỉnh, thành. Cồn Cỏ không tổ chức thôn, tổ dân phố theo Quyết định 3972/QĐ-UBND. Hoàng Sa và Trường Sa chưa có dòng tên trong repo. [Đối chiếu ngày 24/12/2026](docs/doi-chieu-thon-2026-12-24.md) |
| Cơ quan cấp xã | 🟡 Trung tâm phục vụ hành chính công 2.191 xã; công an 1.963; UBND 2.280, trên 3.321 (chỉ tính địa chỉ có số nhà, đường, thôn, tổ hoặc khu) |
| Cơ quan cấp tỉnh | 🟡 Thuế tỉnh 31/34; Thuế cơ sở 210/350; trung tâm phục vụ hành chính công 30 tỉnh; Công an tỉnh 27; UBND tỉnh 31 |

Chỉ nạp địa chỉ ghi theo địa giới sau 1/7/2025. Nguồn còn ghi quận, huyện, thị trấn thì dòng đó
để trống, chờ nguồn mới.

## Dữ liệu cơ quan

Mỗi tỉnh một tệp `data/offices/<mã>-<tên>.csv`. Cột chính:

| Cột | Ý nghĩa |
|---|---|
| `office_id` | `<mã xã hoặc tỉnh>-<loại>-<số>`, ví dụ `00004-ubnd-1` |
| `level` | `tinh` hoặc `xa` |
| `office_type` | `ubnd`, `hcc` (trung tâm phục vụ hành chính công), `diem_tiep_nhan`, `cong_an`, `thue` (chỉ cấp tỉnh), `khac` |
| `address` | `<số nhà, đường, thôn/tổ>, <xã/phường/đặc khu>`; tên tỉnh thêm ở `address_full` trong `dist/` |
| `phone`, `email`, `website`, `working_hours` | Liên hệ |
| `source_id`, `checked_date`, `verification` | Nguồn (khai trong [`data/sources.csv`](data/sources.csv)), ngày đối chiếu, mức xác minh |

Một cơ quan có thể có nhiều dòng từ nhiều nguồn; `scripts/build.py` gộp lại và giữ nguồn của
từng cột trong `provenance` ở `dist/offices.json`. Mô tả đầy đủ: [`datapackage.json`](datapackage.json),
[`schema/office.schema.json`](schema/office.schema.json).

## Nguồn

Chỉ văn bản và trang của cơ quan nhà nước, trang mạng xã hội chính thức, báo đăng lại có số hiệu
văn bản, hoặc xác nhận trực tiếp. Riêng tên thôn có nguồn tạm compiled_list như ghi ở trên. Danh mục xã theo Phụ
lục I Công văn 1027/CTK-CSCL của Cục Thống kê; mã tỉnh theo Quyết định 19/2025/QĐ-TTg. Mọi nguồn
khác: [`data/sources.csv`](data/sources.csv).

Địa giới thay đổi: danh mục gốc 1/7/2025 giữ ở `data/units/base/`, mỗi nghị quyết sau đó ghi vào
`data/units/changes.csv` ([cách làm](data/units/README.md)).

## Chạy trên máy

Dùng Python 3.12 (Node.js 22 cho kiểm thử trang).

```bash
python scripts/serve.py                     # trang tra cứu tại http://127.0.0.1:8080/
python scripts/lookup.py "Ba Đình"          # cơ quan của một xã, phường
python scripts/lookup.py "Hà Nội" --tinh    # cơ quan cấp tỉnh
python -m unittest discover -s tests        # kiểm thử
```

## Đóng góp

Ưu tiên hiện tại: đối chiếu tên thôn, bổ sung lịch sử xã và xác minh địa chỉ cơ quan. Chỗ còn thiếu nhiều nhất (UBND, trung tâm phục vụ hành chính công và công an xã ở một số tỉnh) kèm lý do nằm ở [mục độ phủ còn thiếu](docs/nguon-da-biet.md#độ-phủ-còn-thiếu-rà-26122026-utc).

[Báo sai](../../issues/new?template=bao-sai.yml) ·
[Thêm cơ quan](../../issues/new?template=them-co-quan.yml) ·
[Báo nguồn mới](../../issues/new?template=them-nguon.yml) ·
[Hướng dẫn gửi pull request](CONTRIBUTING.md) ·
[Nguồn đã biết, chưa chép](docs/nguon-da-biet.md) ·
[Người đóng góp](https://github.com/neknaut/vietnam-administrative-database/graphs/contributors)

Tham gia theo [Quy tắc ứng xử](CODE_OF_CONDUCT.md); lỗi bảo mật báo riêng theo [SECURITY.md](SECURITY.md).

## Giấy phép và trích dẫn

- Mã nguồn: [MIT](LICENSE). Dữ liệu (`data/`, `dist/`): [CC BY 4.0](LICENSE-DATA.md), ghi
  *Dữ liệu: vietnam-administrative-database, CC BY 4.0*.
- Ranh giới (`boundaries/`): © OpenStreetMap contributors, [ODbL 1.0](boundaries/LICENSE).
- Trích dẫn: [CITATION.cff](CITATION.cff) (trên GitHub bấm **Cite this repository**), ghi kèm
  phiên bản, ví dụ `v2026.12.23`.

Dự án không liên kết với cơ quan nhà nước nào; dữ liệu cung cấp "nguyên trạng". Văn bản gốc luôn
có giá trị cao hơn dữ liệu ở đây.
