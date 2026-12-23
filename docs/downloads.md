# VietAdminData · Downloads

[Download all formats](https://neknaut.github.io/vietnam-administrative-database/#downloads) · [File sizes & SHA-256](https://neknaut.github.io/vietnam-administrative-database/downloads/downloads.json)

Giải nén gói cần dùng. Với SQL, tạo cơ sở dữ liệu trống trước khi nhập. Các tệp tạo bảng mới có tiền tố `vad_`. Không chạy lại vào cùng schema. Mã hành chính, mã bưu chính và các trường CSV là chuỗi để giữ số 0 đầu. Ô chưa có nguồn giữ giá trị rỗng.

| Format | Import into a new database / Cách mở |
|---|---|
| SQLite | `sqlite3 vietadmindata.sqlite` |
| PostgreSQL | `psql -v ON_ERROR_STOP=1 -d vietnam -f postgresql.sql` |
| MySQL / MariaDB | `mysql --default-character-set=utf8mb4 vietnam < mysql.sql` |
| SQL Server | `sqlcmd -S localhost -d vietnam -E -b -f 65001 -i sqlserver.sql` |
| MongoDB | `mongoimport --db vietnam --collection communes --file communes.jsonl` (lặp lại theo từng tệp JSON Lines) |
| Excel | Mở vietadmindata.xlsx. Mỗi bảng có một sheet và bộ lọc riêng. |
| Parquet | `import pyarrow.parquet as pq; print(pq.read_table("communes.parquet").num_rows)` |
| PostGIS | Bật extension postgis trong PostgreSQL rồi chạy `psql -v ON_ERROR_STOP=1 -d vietnam -f postgis.sql`. |

Seven administrative packages share nine tables. The PostGIS package contains only OSM boundaries. Use a fresh database for imports. All CSV values are strings, including identifiers and blank fields.

- `provinces`, `communes`, `villages`, `offices`, `sources` — tỉnh, xã, thôn, cơ quan và nguồn. Lọc `source_kind = 'compiled_list'` để nhận biết tên thôn chờ đối chiếu. Tên thôn không phải khóa duy nhất.
- `changes`, `province_map_2025`, `population_2025`, `village_audit` — lịch sử, đối chiếu 63 tên tỉnh cũ, số liệu của 23 đơn vị lúc sáp nhập và báo cáo thôn. Số liệu lịch sử không đại diện cho hiện tại.
- `vad_boundaries` — MultiPolygon, EPSG:4326. Ghép `code` với `province_code` (2 ký tự) hoặc `unit_code` (5 ký tự). Ranh giới tham khảo, có thể thiếu hình học.

```sql
SELECT c.unit_code, c.unit_full_name, p.province_full_name, c.postal_code
FROM vad_communes c JOIN vad_provinces p ON p.province_code = c.province_code
WHERE c.unit_code = '00004';
```

Ghi nguồn VietAdminData, CC BY 4.0. Ranh giới © OpenStreetMap contributors, ODbL 1.0. Mỗi ZIP kèm giấy phép và counts.json. Gói trên website được dựng từ main. Bản theo tag nằm trong Releases kể từ lần phát hành tiếp theo.

## Build locally · Python 3.12

```bash
python -m pip install -r requirements-export.txt
python scripts/build.py
python scripts/exporters/national.py --out exports
```
