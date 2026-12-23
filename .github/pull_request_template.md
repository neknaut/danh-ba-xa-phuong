## Thay đổi

- Tỉnh:
- Loại cơ quan: ubnd / hcc / diem_tiep_nhan / cong_an / tram_y_te / khac
- Nguồn (số hiệu văn bản + đường dẫn):

## Tự kiểm tra

- [ ] Chép đúng như nguồn, không tự đoán giá trị còn thiếu
- [ ] Nguồn đã khai báo trong `data/sources.csv`; mỗi dòng có `source_id` và `checked_date`
- [ ] Địa chỉ theo địa chính 2 cấp (không còn quận/huyện)
- [ ] Đã chạy `python scripts/validate.py` (0 lỗi), `python -m unittest discover -s tests`, `python scripts/build.py`
- [ ] Nếu chép từ ảnh/PDF scan: ghi `verification=transcribed`
