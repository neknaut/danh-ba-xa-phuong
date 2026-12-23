## Thay đổi

- Tỉnh/thành phố:
- Loại: cơ quan (ubnd / hcc / diem_tiep_nhan / cong_an / thue / tram_y_te / khac) · nguồn mới · thay đổi địa giới
- Nguồn (số hiệu văn bản + đường dẫn, hoặc cách xác nhận trực tiếp):
- Ngày bạn đối chiếu nguồn:

## Tự kiểm tra

- [ ] Chép đúng như nguồn, không đoán giá trị còn thiếu
- [ ] Nguồn đã khai báo trong `data/sources.csv`; mỗi dòng có `source_id` và `checked_date`
- [ ] Địa chỉ theo địa chính 2 cấp (không còn quận, huyện, thị xã, thị trấn)
- [ ] Không có tên hay số điện thoại riêng của cán bộ
- [ ] Không sửa tay file sinh tự động (`data/units/provinces.csv`, `communes.csv`, `dist/`, `COVERAGE.md`)
- [ ] Đã chạy `python scripts/validate.py` (0 lỗi) và `python scripts/build.py` (nếu sửa trên máy)
