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

Dán đoạn sau vào console của trình duyệt để tra mã bưu chính `11120`. Kết quả có Phường Ba Đình, Hà Nội, mã xã `00004`. Giữ mã ở dạng chuỗi để bảo toàn số 0 đầu.

```js
const base = "https://neknaut.github.io/vietnam-administrative-database/api/v1/";
const response = await fetch(base + "postal/11120.json");
if (!response.ok) throw new Error(response.status);
console.table((await response.json()).communes);
```

[Xem kết quả JSON](https://neknaut.github.io/vietnam-administrative-database/api/v1/postal/11120.json) · [OpenAPI 3.1](https://neknaut.github.io/vietnam-administrative-database/api/v1/openapi.json) · [Hướng dẫn nhập dữ liệu](docs/downloads.md)

## Tải dữ liệu toàn quốc

Bảy gói hành chính dùng chung chín bảng. Gói PostGIS chứa riêng ranh giới theo ODbL. Các liên kết sau lấy bản dựng từ `main`. Tám định dạng mới sẽ có trong Releases từ lần phát hành tiếp theo.

[Excel](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-excel.zip) | [SQLite](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-sqlite.zip) | [PostgreSQL](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-postgresql.zip) | [MySQL / MariaDB](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-mysql.zip) | [SQL Server](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-sqlserver.zip) | [MongoDB](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-mongodb.zip) | [Parquet](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-parquet.zip) | [PostGIS](https://neknaut.github.io/vietnam-administrative-database/downloads/vietadmindata-postgis.zip)

[![Trang tải dữ liệu](docs/downloads.png)](https://neknaut.github.io/vietnam-administrative-database/#downloads)

<details><summary>Xem nhanh các tính năng của website</summary>

![Minh họa tra cứu VietAdminData](docs/tour.gif)

</details>

> Dự án cộng đồng. Tên thôn có nguồn `compiled_list` còn chờ xác minh. Số liệu dân số lịch sử áp dụng tại thời điểm sáp nhập. Hãy đối chiếu nguồn trước khi đến làm thủ tục.

Dùng Python 3.12 chạy `python scripts/serve.py`, rồi mở [localhost](http://127.0.0.1:8080/). Xem [hướng dẫn API và tự triển khai](docs/open-api.md).

## Dữ liệu theo thời điểm

- [63 tên tỉnh cũ → 34 mã tỉnh](data/address_mapping/) và [dân số, diện tích của 23 đơn vị hình thành sau sắp xếp](data/demographics/) theo [Nghị quyết 202/2025/QH15](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/6/202qh.signed.pdf). Mốc 01/07/2025, chưa chuyển đổi địa chỉ cấp xã.
- [Đối chiếu thôn, tổ dân phố theo tỉnh](data/villages/audit.csv). Cột compiled_list cho biết số tên còn chờ xác minh. Xem [cách đọc](data/villages/).

## Lấy dữ liệu

- **Bản cố định:** tải `.zip` ở [Releases](https://github.com/neknaut/vietnam-administrative-database/releases/latest)
  (kèm `SHA256SUMS.txt`).
- **Bản mới nhất:** đọc thẳng từ `main`, ví dụ
  `https://raw.githubusercontent.com/neknaut/vietnam-administrative-database/main/data/units/communes.csv`.

| Tệp | Nội dung |
|---|---|
| [`data/units/provinces.csv`](data/units/provinces.csv) | 34 tỉnh, thành phố |
| [`data/units/communes.csv`](data/units/communes.csv) | 3.321 xã, phường, đặc khu, kèm mã bưu chính |
| [`dist/offices.csv`](dist/offices.csv), [`dist/offices.json`](dist/offices.json) | Cơ quan nhà nước, có nguồn cho từng cột |
| [Tên thôn, tổ dân phố](data/units/villages.csv) | 47.983 tên, trong đó 31.273 tên còn chờ đối chiếu |
| [Mã bưu chính](data/units/postal-codes.csv) | Ghép với danh mục xã bằng `unit_code` |
| [`boundaries/`](boundaries/README.md) | Ranh giới GeoJSON (OpenStreetMap, ODbL) |
| [`datapackage.json`](datapackage.json) | Đường dẫn và schema theo nhóm ([Frictionless Data](https://datapackage.org/)) |

## Xuất từng nhóm dữ liệu

Dùng Python 3.12 tại thư mục gốc của repo. Lệnh xuất không kèm tham số sẽ liệt kê các nhóm hiện có.

```bash
python scripts/build.py
python scripts/export_domain.py
python scripts/export_domain.py villages
python scripts/export_domain.py postal --out ./exports
```

Ví dụ trên tạo `exports/villages.zip` và `exports/postal.zip`. Mỗi gói có `datapackage.json` và giấy phép riêng. Khi nhập CSV, giữ mã ở dạng chuỗi để tránh mất số 0 đầu.

| Nhóm | Nội dung |
|---|---|
| `units`, `offices`, `postal`, `villages` | Đơn vị hành chính, cơ quan, mã bưu chính, thôn và tổ dân phố |
| `historical`, `address_mapping`, `demographics` | Biến động sau sáp nhập, đối chiếu tên tỉnh, số liệu theo thời điểm |
| `geography` | Ranh giới OpenStreetMap theo ODbL |
| `shared` | Danh mục nguồn |

[Cấu trúc dữ liệu](data/README.md) · [Mã xử lý theo nhóm](scripts/domains/) · [Tệp sinh tự động](dist/) · [Trang tra cứu](site/)

Các nhóm y tế, giáo dục, tư pháp, dịch vụ công và giao thông đang ở bước thiết kế, chưa có gói riêng.

## API cho dropdown tỉnh → xã → cơ quan

API JSON tĩnh, đăng cùng trang xem trên GitHub Pages. Gọi `GET` thẳng từ trình duyệt hay máy chủ,
không cần khoá, có CORS. Dữ liệu cập nhật mỗi khi `main` thay đổi. Gốc:
`https://neknaut.github.io/vietnam-administrative-database/api/v1`. Mô tả đầy đủ trong
[`openapi.json`](https://neknaut.github.io/vietnam-administrative-database/api/v1/openapi.json)
(cũng có `openapi.yaml`).

| Đường dẫn (sau gốc v1) | Trả về |
|---|---|
| `/meta.json` | Phiên bản, ngày cập nhật, số bản ghi |
| `/provinces.json` | 34 tỉnh, thành phố |
| `/provinces/{mã tỉnh}.json` | Một tỉnh |
| `/provinces/{mã tỉnh}/communes.json` | Xã, phường, đặc khu của tỉnh (cho dropdown) |
| `/provinces/{mã tỉnh}/offices.json` | Cơ quan cấp tỉnh |
| `/communes.json`, `/communes/{mã xã}.json` | Mọi xã; một xã kèm tỉnh |
| `/communes/{mã xã}/offices.json` | Cơ quan cấp xã, kèm nguồn |
| `/communes/{mã xã}/villages.json`, `/provinces/{mã tỉnh}/villages.json`, `/villages.json` | Thôn, tổ dân phố: loại (thôn, tổ dân phố, ấp, khóm, bản...), tên, các thôn cũ hợp thành, nguồn. Trong `/communes/{mã xã}.json`, `villages.items` cũng có danh sách này |
| `/village-types.json` | Các loại thôn, tổ dân phố |
| `/offices.json`, `/offices/{mã cơ quan}.json` | Mọi cơ quan; một cơ quan |
| `/office-types.json`, `/office-types/{loại}/offices.json` | Các loại cơ quan; mọi cơ quan một loại |
| `/historical/provinces-2025-07-01.json` | Đối chiếu tên tỉnh và số liệu tại thời điểm sắp xếp |
| `/sources.json`, `/changes.json` | Nguồn dữ liệu; thay đổi địa giới sau 1/7/2025 |
| `/search-index.json` | Tên tỉnh, xã, thôn, cơ quan có dấu và không dấu, để lọc phía client |
| `/export/units.json`, `.csv`, `/export/units-tree.json`, `/export/offices.json`, `.csv` | Tải toàn bộ |
| `/geo/provinces.geojson`, `/geo/provinces/{mã tỉnh}.geojson`, `/geo/provinces/{mã tỉnh}/communes.geojson` | Ranh giới (OpenStreetMap, ODbL) |

Mỗi bản ghi có `links` trỏ tới tài nguyên liên quan. Đây là tệp tĩnh nên không có tham số truy
vấn (`q`, `page`, `limit`...): tải danh sách hay `search-index.json` rồi lọc phía client.

```js
const API = "https://neknaut.github.io/vietnam-administrative-database/api/v1";
const provinces = await (await fetch(`${API}/provinces.json`)).json();                // dropdown tỉnh
const communes = await (await fetch(`${API}/provinces/42/communes.json`)).json();     // dropdown xã của tỉnh 42
const offices = await (await fetch(`${API}/communes/${communes[0].code}/offices.json`)).json(); // cơ quan của xã
```

Dựng trên máy: `python scripts/build.py && python scripts/build_api.py` (ra `dist/api/v1`).

## Hiện có gì

Cập nhật 24/12/2026. Chi tiết theo tỉnh: [COVERAGE.md](COVERAGE.md). Ô trống nghĩa là **chưa
có nguồn**; dự án không điền giá trị đoán.

| Phần | Tình trạng |
|---|---|
| Tỉnh, xã: mã, tên, loại, tên không dấu | ✅ 34 tỉnh (25 tỉnh, 9 thành phố); 3.321 xã (2.599 xã, 709 phường, 13 đặc khu) |
| Thay đổi địa giới sau 1/7/2025 | 🟡 4 nghị quyết năm 2026; có thể còn thiếu ([lịch sử](docs/lich-su-thay-doi.md)) |
| Mã bưu chính | 🟡 3.319/3.321 xã (Quyết định 2334/QĐ-BKHCN) |
| Đơn vị hải đảo (`is_island`) | ✅ 21 đơn vị (Công văn 10996/BNV-CQĐP) |
| Ranh giới, diện tích | 🟡 34/34 tỉnh, 3.318/3.321 xã từ OpenStreetMap; diện tích tính từ hình, không phải số chính thức |
| Tên thôn, tổ dân phố | 🟡 47.983 tên ở 3.318/3.321 đơn vị cấp xã. 16.710 dòng có nguồn ngoài bảng tổng hợp. Hà Tĩnh, Thanh Hóa và Hải Phòng không còn tên dùng nguồn tạm. Còn 31.273 dòng `compiled_list` ở 31 tỉnh, thành. Cồn Cỏ không tổ chức thôn, tổ dân phố theo Quyết định 3972/QĐ-UBND. Hoàng Sa và Trường Sa chưa có dòng tên trong repo. [Đối chiếu ngày 24/12/2026](docs/doi-chieu-thon-2026-12-24.md) |
| Cơ quan cấp xã | 🟡 Trung tâm phục vụ hành chính công 1.349 xã; công an 1.013; UBND 1.707 (chỉ tính địa chỉ có số nhà, đường, thôn, tổ hoặc khu) |
| Cơ quan cấp tỉnh | 🟡 Thuế tỉnh 31/34; Thuế cơ sở 162/350; trung tâm phục vụ hành chính công 19 tỉnh; Công an tỉnh 24; UBND tỉnh 30 |

Chỉ nạp địa chỉ ghi theo địa giới sau 1/7/2025. Nguồn còn ghi quận, huyện, thị trấn thì dòng đó
để trống, chờ nguồn mới.

## Dùng thử

```bash
python scripts/lookup.py "Ba Đình"         # cơ quan của một xã, phường
python scripts/lookup.py "Hà Nội" --tinh   # cơ quan cấp tỉnh
```

```python
import pandas as pd
communes = pd.read_csv("data/units/communes.csv", dtype=str)
offices = pd.read_csv("dist/offices.csv", dtype=str)
offices[offices.unit_code == "00004"][["office_type", "address", "phone"]]
```

Mã `province_code` (2 chữ số) và `unit_code` (5 chữ số) là mã nhà nước, dùng để ghép các tệp
với nhau, kể cả GeoJSON. Trang xem dữ liệu nằm trong `site/` (đăng qua GitHub Pages).

## Dữ liệu cơ quan

Mỗi tỉnh một tệp `data/offices/<mã>-<tên>.csv`. Cột chính:

| Cột | Ý nghĩa |
|---|---|
| `office_id` | `<mã xã hoặc tỉnh>-<loại>-<số>`, ví dụ `00004-ubnd-1` |
| `level` | `tinh` hoặc `xa` |
| `office_type` | `ubnd`, `hcc` (trung tâm phục vụ hành chính công), `diem_tiep_nhan`, `cong_an`, `thue`, `tram_y_te`, `khac` |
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

## Lộ trình và cộng đồng

Ưu tiên đối chiếu tên thôn, bổ sung lịch sử xã và xác minh địa chỉ cơ quan. [Xem người đóng góp](https://github.com/neknaut/vietnam-administrative-database/graphs/contributors) hoặc [báo dữ liệu còn thiếu](https://github.com/neknaut/vietnam-administrative-database/issues/new/choose).

## Đóng góp

[Báo sai](../../issues/new?template=bao-sai.yml) ·
[Thêm cơ quan](../../issues/new?template=them-co-quan.yml) ·
[Báo nguồn mới](../../issues/new?template=them-nguon.yml) ·
[Hướng dẫn sửa và gửi pull request](CONTRIBUTING.md) ·
[Nguồn đã biết, chưa chép](docs/nguon-da-biet.md)

Tham gia theo [Quy tắc ứng xử](CODE_OF_CONDUCT.md); lỗi bảo mật báo riêng theo [SECURITY.md](SECURITY.md).

## Giấy phép và trích dẫn

- Mã nguồn: [MIT](LICENSE). Dữ liệu (`data/`, `dist/`): [CC BY 4.0](LICENSE-DATA.md), ghi
  *Dữ liệu: vietnam-administrative-database, CC BY 4.0*.
- Ranh giới (`boundaries/`): © OpenStreetMap contributors, [ODbL 1.0](boundaries/LICENSE).
- Trích dẫn: [CITATION.cff](CITATION.cff) (trên GitHub bấm **Cite this repository**), ghi kèm
  phiên bản, ví dụ `v2026.12.23`.

Dự án không liên kết với cơ quan nhà nước nào; dữ liệu cung cấp "nguyên trạng". Văn bản gốc luôn
có giá trị cao hơn dữ liệu ở đây.
