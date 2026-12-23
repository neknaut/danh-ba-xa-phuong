# Quy tắc cho Claude trong repo này

## Bắt buộc: chỉ dữ liệu sau sáp nhập (từ 1/7/2025)

Mọi dữ liệu nạp vào `data/` phải theo địa giới hành chính 2 cấp có hiệu lực từ 1/7/2025
(34 tỉnh, thành phố; 3.321 xã, phường, đặc khu), cộng các thay đổi ghi trong
`data/units/changes.csv`.

- **Địa chỉ** có dạng `<số nhà, đường, thôn/tổ>, <xã/phường/đặc khu>, <tỉnh/thành phố>`.
  Tên xã, phường, đặc khu và tỉnh phải đúng danh mục trong `data/units/`.
- **Địa chỉ phải đủ chi tiết**: có số nhà, đường, thôn, tổ, khu hoặc ấp. Nguồn chỉ ghi tên xã hay
  tên cơ quan ("Phường X", "Trụ sở UBND xã Y") thì không nạp (`address_lacks_detail` trong
  `scripts/vn_text.py`).
- **Không nạp** địa chỉ còn:
  - quận, huyện, thị xã, thị trấn, hoặc thành phố trực thuộc tỉnh (ví dụ "TP Sơn La");
  - tên xã, phường hay tỉnh cũ không còn trong danh mục;
  - cách tả theo tòa nhà cũ thay cho địa chỉ, như "Trụ sở xã X (cũ)" hoặc "UBND huyện Y cũ".
- **Tên cơ quan** dùng tên sau sắp xếp, ví dụ "Thuế tỉnh X", "Công an phường Y".
- **Nguồn** phải là văn bản hoặc trang ban hành, cập nhật từ 1/7/2025 trở đi. Văn bản trước
  ngày đó chỉ dùng khi nó công bố trụ sở cho đơn vị mới.
- Nguồn ghi lẫn địa chỉ cũ và mới thì chỉ nạp dòng đạt. Script import phải lọc và in ra các
  dòng bị bỏ, không âm thầm sửa địa chỉ cũ thành địa chỉ mới.
- Không tự suy ra địa chỉ mới từ địa chỉ cũ. Nguồn không ghi theo địa giới mới thì để trống.

## Tìm nguồn

- Được dùng Google, Bing hay công cụ tìm kiếm khác (kể cả `site:gov.vn`) để **tìm** văn bản và trang
  nhà nước. Dữ liệu phải chép từ chính trang hoặc văn bản tìm được; `url` trong `data/sources.csv`
  trỏ tới trang đó, không trỏ tới trang kết quả tìm kiếm.
- Không chép từ đoạn trích của công cụ tìm kiếm, Google Maps hay bản đồ, vì chúng không phải văn bản
  ban hành và điều khoản không cho sao chép.
- Báo và trang tổng hợp chỉ dùng làm đầu mối để tìm văn bản gốc. Trang luật đăng lại nguyên văn
  văn bản (có số hiệu) chỉ dùng khi không tìm được bản trên trang nhà nước, và ghi rõ trong cột
  `notes` của nguồn. Không tìm được văn bản thì ghi vào `docs/nguon-da-biet.md`, không nạp.

## Nguyên tắc chung

Theo [CONTRIBUTING.md](CONTRIBUTING.md): chỉ chép, không đoán; chỉ nguồn nhà nước; mỗi dòng có
`source_id` khai báo trong `data/sources.csv`; không ghi thông tin cá nhân của cán bộ.
Trước khi commit, chạy `python scripts/validate.py`, `python -m unittest discover -s tests` và
`python scripts/build.py`.
