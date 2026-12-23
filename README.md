# vietnam-administrative-database

**Cơ sở dữ liệu hành chính Việt Nam** · *Vietnam administrative database*

Đơn vị hành chính và cơ quan nhà nước theo địa chính 2 cấp (từ 1/7/2025), có nguồn văn bản cho từng giá trị.
*Administrative units and government offices under Vietnam's two-tier system, with a cited source for every value.*

[![validate](https://github.com/neknaut/vietnam-administrative-database/actions/workflows/validate.yml/badge.svg)](https://github.com/neknaut/vietnam-administrative-database/actions/workflows/validate.yml)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)
[![Boundaries: ODbL](https://img.shields.io/badge/boundaries-ODbL%201.0-lightgrey.svg)](boundaries/LICENSE)
[![Release](https://img.shields.io/github/v/release/neknaut/vietnam-administrative-database?sort=date)](https://github.com/neknaut/vietnam-administrative-database/releases/latest)
![Tỉnh: 34](https://img.shields.io/badge/t%E1%BB%89nh-34-success)
![Xã: 3.321](https://img.shields.io/badge/x%C3%A3%2C%20ph%C6%B0%E1%BB%9Dng-3.321-success)
![Ranh giới: 34 tỉnh, 3.318 xã](https://img.shields.io/badge/ranh%20gi%E1%BB%9Bi-34%20t%E1%BB%89nh%2C%203.318%20x%C3%A3-informational)

[English](README.en.md) · [Trang xem](#trang-xem-dữ-liệu) · [Đóng góp](CONTRIBUTING.md) · [Độ phủ](COVERAGE.md) · [Lịch sử thay đổi địa giới](docs/lich-su-thay-doi.md) · [Nguồn đã biết](docs/nguon-da-biet.md)

> **Lưu ý:** đây là dự án cộng đồng, **không phải ấn phẩm chính thức** của cơ quan nhà nước.
> Dữ liệu có thể chưa đầy đủ hoặc đã cũ. Trước khi đến làm thủ tục, hãy gọi điện hoặc kiểm tra
> trên Cổng dịch vụ công quốc gia.

## Bắt đầu nhanh

Không cần cài gì, chọn một cách:

| Cách | Dùng khi |
|---|---|
| Tải bản phát hành mới nhất ở [Releases](https://github.com/neknaut/vietnam-administrative-database/releases/latest): tệp `.zip` dữ liệu, `.zip` ranh giới, kèm `SHA256SUMS.txt` | Cần một phiên bản cố định để dùng hoặc trích dẫn |
| Đọc thẳng tệp trên GitHub, ví dụ `https://raw.githubusercontent.com/neknaut/vietnam-administrative-database/main/data/units/communes.csv` | Luôn lấy dữ liệu mới nhất từ `main` |
| `git clone https://github.com/neknaut/vietnam-administrative-database.git` | Muốn chạy script tra cứu, kiểm tra hoặc đóng góp |

Tệp hay dùng nhất:

| Tệp | Nội dung |
|---|---|
| [`data/units/provinces.csv`](data/units/provinces.csv) | 34 tỉnh, thành phố |
| [`data/units/communes.csv`](data/units/communes.csv) | 3.321 xã, phường, đặc khu, kèm mã bưu chính |
| [`dist/offices.json`](dist/offices.json), [`dist/offices.csv`](dist/offices.csv) | Cơ quan nhà nước, có nguồn cho từng giá trị |
| [`boundaries/provinces.geojson`](boundaries/provinces.geojson), [`boundaries/communes/`](boundaries/communes/) | Ranh giới GeoJSON (OpenStreetMap, ODbL) |
| [`datapackage.json`](datapackage.json) | Mô tả mọi tệp theo chuẩn [Frictionless Data Package](https://datapackage.org/) |

Script trong `scripts/` chỉ cần Python 3.9 trở lên, không cần thư viện ngoài (trừ
`build_boundaries.py`).

## Mục lục

- [Bắt đầu nhanh](#bắt-đầu-nhanh)
- [Vì sao có dự án này](#vì-sao-có-dự-án-này)
- [Hiện có gì](#hiện-có-gì)
- [Trang xem dữ liệu](#trang-xem-dữ-liệu)
- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Mô tả dữ liệu](#mô-tả-dữ-liệu)
- [Cách dùng](#cách-dùng)
- [Nguồn dữ liệu](#nguồn-dữ-liệu)
- [Cập nhật khi địa giới thay đổi](#cập-nhật-khi-địa-giới-thay-đổi)
- [Đóng góp](#đóng-góp)
- [Giấy phép](#giấy-phép)
- [Trích dẫn](#trích-dẫn)
- [Miễn trừ trách nhiệm](#miễn-trừ-trách-nhiệm)

## Vì sao có dự án này

Từ 1/7/2025 Việt Nam bỏ cấp huyện, còn 34 tỉnh, thành phố và 3.321 xã, phường, đặc khu.
Địa chỉ, số điện thoại, giờ làm việc của UBND, trung tâm phục vụ hành chính công, công an,
trạm y tế ở các đơn vị mới đang nằm rải rác trong thông báo, file PDF và ảnh chụp của từng
tỉnh. Dự án gom về một chỗ, theo mã số nhà nước, để người dân và lập trình viên tra cứu, dùng lại.

## Hiện có gì

Cập nhật 23/12/2026.

| Phần | Tình trạng |
|---|---|
| Tỉnh, thành phố: mã, tên, loại, tên tiếng Anh | ✅ 34/34 (26 tỉnh, 8 thành phố) |
| Xã, phường, đặc khu: mã, tên, loại, tỉnh, tên tiếng Anh | ✅ 3.321/3.321 (2.599 xã, 709 phường, 13 đặc khu) |
| Nhật ký thay đổi địa giới sau 1/7/2025 | 🟡 4 nghị quyết năm 2026 đã ghi; có thể còn thiếu |
| Mã bưu chính | ✅ 3.319/3.321 xã, theo danh mục kèm Quyết định 2334/QĐ-BKHCN ngày 24/8/2025 (đăng trên Cổng thông tin Bộ KH&CN). Còn trống xã Tam Dương Bắc (Phú Thọ, văn bản ghi mã 6 chữ số) và xã Nghi Dương (Hải Phòng, văn bản ghi lỗi #VALUE! thay cho tên) |
| Ranh giới, diện tích, GeoJSON | 🟡 Ranh giới 34/34 tỉnh, 3.318/3.321 xã từ OpenStreetMap (ODbL, dữ liệu ngày 22/12/2026), xem [boundaries/](boundaries/README.md); diện tích tính từ hình OSM, không phải số chính thức. Còn thiếu đặc khu Hoàng Sa, Trường Sa, xã Hưng Long (TP Hồ Chí Minh); ranh giới tỉnh Khánh Hòa ghép từ các xã vì quan hệ tỉnh trên OSM hỏng. Diện tích chính thức: các nghị quyết sắp xếp năm 2025 giao Chính phủ công bố; đến 23/12/2026 chưa thấy 34 nghị quyết công bố |
| Trang xem theo tỉnh, xã, cơ quan | ✅ Trong `site/`, tự đăng lên GitHub Pages khi bật |
| Đơn vị ở hải đảo (cột `is_island`) | ✅ 21 đơn vị (13 đặc khu, 8 xã) theo Công văn 10996/BNV-CQĐP của Bộ Nội vụ |
| Cơ quan nhà nước | 🟡 Một phần; tỉnh nào cũng có ít nhất một cơ quan. Cấp xã: công an 1.042/3.321 (Hà Nội, TP Hồ Chí Minh, Thanh Hóa, Khánh Hòa, Bắc Ninh, Tây Ninh, Đắk Lắk, Đồng Nai, Lạng Sơn, Cà Mau), UBND 356 (Hà Nội 85, Đà Nẵng, Lai Châu, Sơn La, Lạng Sơn), trung tâm phục vụ hành chính công 1.442 (Hà Nội, Hải Phòng, Đà Nẵng, Cần Thơ, Nghệ An, Cà Mau, Lạng Sơn, Tây Ninh, Lâm Đồng, Quảng Ngãi, Quảng Ninh, Đồng Nai, Lai Châu, Sơn La, Phú Thọ, Tuyên Quang 51). Cấp tỉnh: Thuế tỉnh, thành phố 30/34 (thiếu Lai Châu, Lạng Sơn, Ninh Bình, Lâm Đồng); Thuế cơ sở 179/350 ở 20 tỉnh; UBND tỉnh 2; trung tâm phục vụ hành chính công tỉnh 19 trụ sở ở 16 tỉnh; Công an tỉnh 2. Chỉ nạp địa chỉ ghi theo địa giới sau 1/7/2025 |

Chi tiết theo tỉnh và loại cơ quan: [COVERAGE.md](COVERAGE.md).
Ô trống nghĩa là **chưa có nguồn**, không phải "không có". Dự án không điền giá trị đoán.

## Trang xem dữ liệu

Trang tĩnh trong `site/`, đọc `dist/site-data.json`: chọn tỉnh, xem danh sách xã, phường, đặc khu,
bấm vào một đơn vị để xem trụ sở cơ quan kèm nguồn văn bản. Ô tìm kiếm nhận chữ có dấu,
không dấu và mã số. Trang chỉ để xem; góp ý và sửa dữ liệu đi qua issue và pull request.

Xem trên máy:

```bash
python scripts/build.py
mkdir -p /tmp/site && cp site/* dist/site-data.json /tmp/site/
python -m http.server -d /tmp/site 8000   # mở http://localhost:8000
```

Quy trình `.github/workflows/pages.yml` dựng lại và đăng trang mỗi khi `data/`, `scripts/`
hoặc `site/` đổi trên `main`. Quy trình chỉ đăng khi chủ repo đã bật
**Settings → Pages → Source: GitHub Actions**; chưa bật thì nó bỏ qua.

## Cấu trúc thư mục

```
data/
├── sources.csv              Sổ nguồn: mỗi văn bản/trang một dòng
├── units/
│   ├── base/                Danh mục gốc ngày 1/7/2025
│   ├── changes.csv          Nhật ký thay đổi sau 1/7/2025
│   ├── provinces.csv        Danh mục tỉnh hiện hành      (sinh tự động)
│   └── communes.csv         Danh mục xã hiện hành        (sinh tự động)
├── offices/
│   └── 01-ha-noi.csv        Cơ quan của từng tỉnh, mỗi tỉnh một file
└── raw/                     Bản chép nguyên văn văn bản nguồn
dist/                        Bản gộp để dùng               (sinh tự động)
├── offices.json             Cơ quan, kèm nguồn từng cột
├── offices.csv              Bản phẳng
├── directory.json           Tỉnh → cơ quan tỉnh, xã → cơ quan xã
└── site-data.json           Dữ liệu gọn cho trang xem
site/                        Trang xem tĩnh (HTML, JS, CSS)
schema/office.schema.json    JSON Schema cho dist/offices.json
datapackage.json             Mô tả theo chuẩn Frictionless Data
CITATION.cff                 Thông tin trích dẫn
scripts/                     Công cụ, Python 3.9+, không cần thư viện ngoài
tests/                       Kiểm thử bằng dữ liệu giả (Python, và tests/js cho trang xem)
docs/                        Lịch sử thay đổi, nguồn đã biết
boundaries/                  Ranh giới từ OpenStreetMap, giấy phép ODbL (tách riêng)
.github/workflows/           CI kiểm tra dữ liệu, đăng trang xem, tạo bản phát hành
```

## Mô tả dữ liệu

### `data/units/provinces.csv`

| Cột | Ví dụ | Ý nghĩa |
|---|---|---|
| `province_code` | `01` | Mã tỉnh, 2 chữ số (Quyết định 19/2025/QĐ-TTg) |
| `province_name` | `Hà Nội` | Tên |
| `province_full_name` | `Thành phố Hà Nội` | Tên đầy đủ |
| `province_type` | `Thành phố` | `Tỉnh` hoặc `Thành phố` |
| `name_en`, `full_name_en` | `Ha Noi`, `Ha Noi City` | Phiên âm bỏ dấu, không phải tên chính thức |
| `source_id` | `qd-19-2025` | Nguồn của giá trị hiện hành |
| `updated_by` | `2026-09-20-bac-ninh` | Thay đổi gần nhất trong `changes.csv` |

### `data/units/communes.csv`

| Cột | Ví dụ | Ý nghĩa |
|---|---|---|
| `unit_code` | `00004` | Mã xã, 5 chữ số (Cục Thống kê) |
| `unit_name`, `unit_full_name` | `Ba Đình`, `Phường Ba Đình` | Tên, tên đầy đủ |
| `unit_type` | `Phường` | `Xã`, `Phường` hoặc `Đặc khu` |
| `province_code` | `01` | Tỉnh |
| `name_en`, `full_name_en` | `Ba Dinh`, `Ba Dinh Ward` | Phiên âm bỏ dấu |
| `postal_code`, `postal_source_id` | | Mã bưu chính 5 chữ số theo Quyết định 2334/QĐ-BKHCN |
| `source_id`, `updated_by` | `nso-1027-2025` | Nguồn, thay đổi gần nhất |

### `data/offices/<mã tỉnh>-<tên>.csv`

| Cột | Ý nghĩa |
|---|---|
| `office_id` | `<mã xã hoặc mã tỉnh>-<loại>-<số>`, ví dụ `00004-ubnd-1`, `01-cong_an-1` |
| `level` | `tinh` (cấp tỉnh) hoặc `xa` (cấp xã) |
| `province_code`, `unit_code`, `unit_name` | Mã tỉnh; mã, tên xã (để trống với cơ quan cấp tỉnh) |
| `office_type` | `ubnd` UBND · `hcc` Trung tâm phục vụ hành chính công · `diem_tiep_nhan` điểm tiếp nhận hồ sơ · `cong_an` Công an · `thue` Thuế tỉnh, thành phố (chỉ cấp tỉnh) · `tram_y_te` Trạm y tế (chỉ cấp xã) · `khac` cơ quan hành chính khác |
| `name` | Tên cơ quan như nguồn ghi |
| `address` | Địa chỉ theo địa chính 2 cấp, không còn quận, huyện, thị xã, thị trấn |
| `latitude`, `longitude` | Toạ độ WGS84 |
| `phone`, `email` | Nhiều giá trị cách nhau bằng `;` |
| `website`, `facebook`, `zalo` | Trang chính thức, https |
| `working_hours`, `reception_schedule` | Giờ làm việc, lịch tiếp công dân |
| `source_id`, `checked_date`, `verification` | Nguồn, ngày đối chiếu, mức xác minh (`transcribed`, `checked`, `stale_suspected`) |
| `notes` | Ghi chú |

Một cơ quan có thể có nhiều dòng cùng `office_id`, mỗi dòng từ một nguồn. `scripts/build.py`
gộp lại; mỗi cột giữ nguồn riêng trong `provenance`:

```json
{
  "office_id": "00004-ubnd-1",
  "level": "xa",
  "province_code": "01",
  "unit_code": "00004",
  "unit_name": "Ba Đình",
  "office_type": "ubnd",
  "address": "Số 2, phố Trúc Bạch, phường Ba Đình",
  "address_full": "Số 2, phố Trúc Bạch, phường Ba Đình, Thành phố Hà Nội",
  "provenance": {
    "address": {"source_id": "hn-729-2025", "checked_date": "2026-12-23", "verification": "transcribed"}
  }
}
```

## Cách dùng

**Dòng lệnh**

```bash
python scripts/lookup.py "Ba Đình"           # cơ quan của một phường, xã
python scripts/lookup.py "Hà Nội" --tinh     # cơ quan cấp tỉnh
```

**Python, đọc CSV**

```python
import csv
with open("data/units/communes.csv", encoding="utf-8") as f:
    communes = list(csv.DictReader(f))
ha_noi = [c for c in communes if c["province_code"] == "01"]
print(len(ha_noi))  # 126
```

**JavaScript, đọc JSON**

```js
const offices = await (await fetch(
  "https://raw.githubusercontent.com/neknaut/vietnam-administrative-database/main/dist/offices.json"
)).json();
const ubnd = offices.filter(o => o.office_type === "ubnd" && o.province_code === "01");
```

**pandas**

```python
import pandas as pd
communes = pd.read_csv("data/units/communes.csv", dtype=str)
communes.groupby(["province_code", "unit_type"]).size()
```

**Ranh giới GeoJSON, geopandas**

```python
import geopandas as gpd
communes = gpd.read_file("boundaries/communes/01-ha-noi.geojson")
communes[["unit_code", "unit_full_name", "area_km2"]].head()
```

`unit_code` và `province_code` trong GeoJSON là mã chính thức, ghép được với
`data/units/communes.csv`. `area_km2` tính từ hình OpenStreetMap, không phải số chính thức.

GeoJSON ranh giới (OpenStreetMap, ODbL) nằm ở [boundaries/](boundaries/README.md): `provinces.geojson`, mỗi tỉnh một tệp xã trong `communes/`, diện tích và khung bao trong `index.csv`. Tạo lại bằng `scripts/build_boundaries.py`, xem cách làm trong [boundaries/README.md](boundaries/README.md). Toạ độ cơ quan, khi có, nằm ở
`latitude`, `longitude` trong `dist/offices.json`.

## Nguồn dữ liệu

- Chỉ dùng văn bản và trang công khai của cơ quan nhà nước, trang mạng xã hội chính thức của
  cơ quan, báo chí đăng lại có ghi số hiệu văn bản gốc, hoặc xác nhận trực tiếp của người đóng góp.
  Không chép từ bộ dữ liệu, trang tổng hợp của bên thứ ba.
- Mỗi nguồn khai báo một lần trong [`data/sources.csv`](data/sources.csv): loại nguồn, cơ quan
  ban hành, số hiệu, ngày ban hành, tiêu đề, đường dẫn, ngày truy cập, cách đã đối chiếu.
- Mỗi dòng dữ liệu trỏ tới nguồn bằng `source_id`.

Nguồn chính hiện dùng:

| Dữ liệu | Nguồn |
|---|---|
| Mã, tên 3.321 xã, phường, đặc khu | Phụ lục I kèm Công văn 1027/CTK-CSCL ngày 25/6/2025 của Cục Thống kê |
| Mã 34 tỉnh, thành phố | Quyết định 19/2025/QĐ-TTg |
| Thay đổi năm 2026 | Nghị quyết 237/NQ-UBTVQH16, 36/2026/QH16, 39/2026/QH16, 388/NQ-UBTVQH16 |
| Trụ sở UBND Hà Nội | Thông báo 729/TB-UBND ngày 25/6/2025 của UBND TP Hà Nội |

## Cập nhật khi địa giới thay đổi

`data/units/base/` giữ nguyên danh mục ngày 1/7/2025. Mỗi nghị quyết điều chỉnh sau đó được
ghi vào [`data/units/changes.csv`](data/units/changes.csv), mỗi cột thay đổi một dòng, có ngày
hiệu lực và số hiệu nghị quyết. `scripts/apply_changes.py` áp các thay đổi đã đến ngày hiệu lực
để sinh danh mục hiện hành và [lịch sử thay đổi](docs/lich-su-thay-doi.md). Chi tiết:
[data/units/README.md](data/units/README.md).

## Đóng góp

- [Báo thông tin sai](../../issues/new?template=bao-sai.yml)
- [Thêm cơ quan còn thiếu](../../issues/new?template=them-co-quan.yml)
- [Báo nguồn mới](../../issues/new?template=them-nguon.yml)
- Tự sửa và gửi pull request: xem [CONTRIBUTING.md](CONTRIBUTING.md)
- Khi tham gia, theo [Quy tắc ứng xử](CODE_OF_CONDUCT.md). Lỗi bảo mật: báo riêng, xem [SECURITY.md](SECURITY.md)

Mỗi pull request được kiểm tra tự động: đúng cấu trúc, mọi dòng có nguồn, địa chỉ theo địa
chính 2 cấp, không mâu thuẫn giữa các nguồn.

```bash
python scripts/validate.py
python scripts/check_package.py   # datapackage.json, boundaries/, CITATION.cff
python -m unittest discover -s tests
python scripts/build.py
```

## Giấy phép

- Mã nguồn (`scripts/`, `tests/`): [MIT](LICENSE)
- Dữ liệu (`data/`, `dist/`): [CC BY 4.0](LICENSE-DATA.md). Khi dùng lại, ghi:
  *Dữ liệu: vietnam-administrative-database, CC BY 4.0*
- Ranh giới (`boundaries/`): © OpenStreetMap contributors, [ODbL 1.0](boundaries/LICENSE). Khi dùng lại phần này,
  ghi "© OpenStreetMap contributors" và giữ giấy phép ODbL

Nội dung gốc là văn bản hành chính của cơ quan nhà nước, không thuộc đối tượng bảo hộ quyền
tác giả theo Điều 15 Luật Sở hữu trí tuệ.

## Trích dẫn

Thông tin trích dẫn ở [CITATION.cff](CITATION.cff); trên GitHub, bấm **Cite this repository**
ở cột bên phải để lấy APA hoặc BibTeX. Ghi kèm phiên bản (tag ngày, ví dụ `v2026.12.23`) để
người khác lấy đúng bộ dữ liệu bạn đã dùng. Nếu dùng ranh giới, ghi thêm
"© OpenStreetMap contributors".

## Miễn trừ trách nhiệm

Dự án do cộng đồng duy trì, không liên kết và không đại diện cho cơ quan nhà nước nào. Dữ liệu
được cung cấp "nguyên trạng", không bảo đảm đầy đủ hay chính xác. Văn bản gốc của cơ quan nhà
nước luôn có giá trị cao hơn dữ liệu ở đây.
