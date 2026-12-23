# API dữ liệu mở v1

[Thử API trên trình duyệt](https://neknaut.github.io/vietnam-administrative-database/#api) · [OpenAPI 3.1](https://neknaut.github.io/vietnam-administrative-database/api/v1/openapi.json) · [Danh mục](https://neknaut.github.io/vietnam-administrative-database/api/v1/index.json)

Dùng GET, không cần tài khoản hoặc khóa. API tĩnh không xử lý tham số truy vấn. Giữ mã dưới dạng chuỗi. Khi tệp không tồn tại, kiểm tra HTTP 404 trước khi đọc JSON.

```js
const base = "https://neknaut.github.io/vietnam-administrative-database/api/v1/";
const response = await fetch(base + "postal/11120.json");
if (!response.ok) throw Error(response.status);
const { communes } = await response.json();
console.table(communes);
```

| Đường dẫn mẫu | Nội dung và giới hạn |
|---|---|
| `health.json` | Số bản ghi của lần dựng thành công. Không đo thời gian hoạt động của máy chủ. |
| `coverage.json` | Số xã có địa chỉ, mã bưu chính và số cơ quan theo loại của từng tỉnh. |
| `quality.json` | Số tên chờ đối chiếu, chênh lệch với tổng theo phương án hoặc số liệu sau sắp xếp. Giá trị trống nghĩa là chưa có mốc so sánh. |
| `versions.json` | Phiên bản API, phiên bản trích dẫn và liên kết danh sách bản phát hành. `last_observation` là ngày kiểm tra trường hoặc truy cập nguồn gần nhất trong bộ dữ liệu. |
| `changelog.json` | Các thay đổi hành chính đã ghi nhận, mới nhất trước. |
| `postal/11120.json` | Các xã dùng mã bưu chính này, kèm mã nguồn. |
| `mapping/communes/26248.json` | Thông tin hiện hành và các thay đổi từ 01/07/2025. `pre_merger_status: unavailable` nghĩa là chưa có bảng quy đổi cấp xã trước ngày này. |
| `historical/provinces-2025-07-01.json` | Đối chiếu 63 tên cấp tỉnh, 34 mã và số liệu khi sắp xếp. |
| `neighbors/01.json`, `neighbors/00004.json` | Các đơn vị cùng cấp có đoạn biên trùng hai đầu mút trong GeoJSON. Có thể bỏ sót khi hình bị giản lược. Không tính tiếp xúc tại một điểm. Kiểm tra `has_geometry` trước khi dùng. © OpenStreetMap contributors, ODbL 1.0. |
| `search/01.json` | Tên tỉnh, xã, thôn và cơ quan trong một tỉnh. Lọc trường `ascii` phía ứng dụng. |
| `search/villages.json` | Danh sách gọn toàn quốc. `code` là mã xã, nhiều thôn có chung mã. `provisional` đánh dấu nguồn tổng hợp. |
| `export/01.csv`, `export/01.xlsx`, `provinces/01/communes.json` | Danh mục xã một tỉnh. CSV và Excel có thêm mã bưu chính và thông tin nguồn. |

Để kiểm tra địa chỉ, xem `offices/{id}.json` → `provenance.address` → `source_id` rồi tra `sources.json`. Trạng thái `transcribed` chỉ cho biết trường đã được chép từ nguồn. Chỉ `checked` mới được bộ lọc địa chỉ đã xác minh hiển thị.

## Chạy cục bộ và đóng góp

Dùng Python 3.12 và Node.js 22 trở lên. Chạy trong thư mục gốc sau khi clone repo.

```bash
python -m unittest discover -s tests
node --test tests/js/*.test.mjs
python scripts/serve.py
```

Mở [trang cục bộ](http://127.0.0.1:8080/) hoặc [API cục bộ](http://127.0.0.1:8080/api/v1/index.json). Để tự triển khai, sao chép nội dung site/ và dist/site-data.json vào thư mục web sau khi chạy build.py, đặt API_BASE_URL trỏ tới gốc v1, rồi chạy `python scripts/build_api.py <thư-mục-web>/api`. Với GitHub Pages, bật nguồn GitHub Actions. Cập nhật liên kết kho, đường dẫn canonical và ngày trích dẫn khi phát hành bản riêng.

Trang lưu giao diện, danh bạ, báo cáo và một số danh sách thôn đã mở để dùng ngoại tuyến. Cần có kết nối lần đầu. Xóa dữ liệu trang trong trình duyệt để bỏ bản lưu. Bản đồ, tải tệp và các truy vấn API khác cần mạng.

## Vận hành

- Khi có PR, kiểm thử Python dựng API và đối chiếu dữ liệu. Trên main, workflow Pages dựng lại website và API khi thay đổi nguồn, ranh giới hoặc mã.
- Data quality tạo báo cáo sau cập nhật và hằng ngày lúc 02:23 giờ Việt Nam. Hằng tuần vào thứ Hai lúc 03:47, quy trình gửi HEAD tới URL đã khai báo, lưu HTTP, ETag và Last-Modified để so với mốc lưu trong cache. Có thể chạy thủ công. Mở Artifacts để xem data-quality và review-sources.
- Lần đầu hoặc sau khi cache hết hạn sẽ lập mốc mới. Chuyển hướng, thiếu HEAD hoặc lỗi mạng cần kiểm tra thủ công. Quy trình không tự phát hiện mọi văn bản mới và không tự sửa dữ liệu.
- Mã trong scripts/ chia theo core, domains, importers, validators, exporters, api, reports và audits. Đường dẫn CSV và các lệnh hiện có vẫn dùng được. Khai báo endpoint mới trong scripts/api/catalog.py và thêm kiểm thử ở tests/test_build_api.py.
- Dữ liệu hành chính theo CC BY 4.0. Ranh giới và dữ liệu giáp ranh theo ODbL 1.0. Mã nguồn theo MIT. Xem [hướng dẫn đóng góp](../CONTRIBUTING.md).
