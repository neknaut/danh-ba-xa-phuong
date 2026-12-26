# Nguồn đã biết, chưa chép

Đầu mối cho người đóng góp. Chép xong một nguồn thì khai trong `data/sources.csv` và xoá dòng ở đây.
Chỉ nhận địa chỉ theo địa giới sau 1/7/2025 (xem [CONTRIBUTING.md](../CONTRIBUTING.md#quy-tắc)).

## Độ phủ còn thiếu (rà 26/12/2026 UTC)

Chưa đủ. Trên 3.321 xã, phường, đặc khu: UBND 2.280, Trung tâm Phục vụ hành chính công (TTPVHCC) 2.191, công an xã 1.963. Số liệu từng tỉnh ở [COVERAGE.md](../COVERAGE.md). Các ô thiếu nhiều nhất và lý do chưa nạp:

| Loại | Tỉnh thiếu nhiều | Lý do chính |
|---|---|---|
| UBND | TP Hồ Chí Minh (109), Nghệ An (99), Phú Thọ (95), Thanh Hóa (83), Tuyên Quang (79), Lâm Đồng (63), Hải Phòng (62), Quảng Ngãi (60) | Danh sách báo chỉ tả tòa nhà cũ hoặc là ảnh; trang xã chỉ ghi tên xã, hoặc không mở được |
| TTPVHCC | TP Hồ Chí Minh (102), Đắk Lắk (99), Bắc Ninh (98), Ninh Bình (128), Hưng Yên (103), Hà Tĩnh (69), Cao Bằng (55), Điện Biên (45), An Giang (81), Gia Lai (76), Quảng Trị (62) | HCM: Phụ lục II Thông báo 243 chỉ có trên `svhtt` (không mở được từ máy làm việc). Quảng Trị: văn bản chính thức chỉ ghi "Trụ sở UBND xã X" cho phần lớn xã. Các tỉnh khác chưa thấy danh sách toàn tỉnh trên trang nhà nước |
| Công an xã | Gia Lai (134), Lâm Đồng (123), Phú Thọ (128), Quảng Trị (78), Quảng Ngãi (96), Đà Nẵng (94), Lào Cai (98), Thái Nguyên (91), Cao Bằng (55), Điện Biên (44), An Giang (85) | Chỉ thấy trang công ty luật, trang tổng hợp (không dùng); danh sách điểm căn cước không nói là trụ sở Công an |

Ba điểm có thể mở khóa nhanh nhất: (1) bản PDF Phụ lục II Thông báo 243/TB-UBND từ mạng Việt Nam (khoảng 100 TTPVHCC HCM); (2) danh sách TTPVHCC xã của Bắc Ninh, Hưng Yên, Ninh Bình, Hà Tĩnh nếu trang tỉnh mở lại; (3) văn bản trụ sở Công an cấp xã do Công an tỉnh ký.

## Đầu mối cụ thể

| Tỉnh | Văn bản | Nội dung | Ghi chú |
|---|---|---|---|
| Cả nước | Nghị quyết điều chỉnh địa giới sau 1/7/2025 chưa có trong `data/units/changes.csv` | Thay đổi tỉnh, xã | Đã ghi 4 nghị quyết năm 2026 |
| Hà Nội | Thông báo 729/TB-UBND ngày 25/6/2025 | Trụ sở UBND 126 xã, phường | Còn thiếu STT 86–126 |
| Hà Tĩnh | Thông báo 354/TB-UBND năm 2025, phụ lục | Trụ sở Đảng ủy, UBND 69 xã, phường | Cổng hatinh.gov.vn báo "tạm thời gián đoạn" (12/2026); chỉ thấy bản chép trên trang luật, không dùng được |
| Cao Bằng | Công văn 1826/UBND-KT ngày 20/6/2025 (Báo Cao Bằng đưa tin) | Trụ sở làm việc các xã, phường mới | Cần xem địa chỉ có theo địa giới mới không |
| Tuyên Quang | Văn bản của tỉnh về các xã thuộc tỉnh Hà Giang cũ | Trung tâm phục vụ hành chính công | Thông báo 78/TB-UBND chỉ có 51 xã của Tuyên Quang cũ. Đã có Thông báo 08/TB-UBND (10/7/2025) thay thế, đủ 124 xã, phường (xem dòng Tuyên Quang TTPVHCC xã) |
| Cả nước | Cổng TTĐT Chính phủ, trang Thông tin tỉnh thành (`chinhphu.vn/thong-tin-tinh-thanh?city=<mã>`) | Trụ sở UBND tỉnh | Đã chép 30/34 tỉnh; Đồng Nai chép từ Công văn 1262/UBND-TH ngày 21/5/2026. Chưa đạt: Hà Nội ("Hoàn Kiếm", không ghi phường), Cao Bằng (còn "phường Đề Thám, thành phố Cao Bằng"), Quảng Ninh ("Phường Hồng Hà, Thành phố Hạ Long"). Rà 25/12/2026: Kế hoạch 287/KH-UBND (10/2025) của Hà Nội được trích là ghi "số 12 Lê Lai, phường Hoàn Kiếm" nhưng tệp trên `datafiles.hanoi.gov.vn` lỗi 503; Cao Bằng "Số 011 Hoàng Đình Giong" chỉ thấy trên trang công ty luật; cổng `caobang.gov.vn` chặn, `hanoi.gov.vn`, `quangninh.gov.vn` lỗi 503 |
| Nhiều tỉnh | Trang `congan.<tỉnh>.gov.vn` | Trụ sở Công an tỉnh | Chưa có: Hà Nội, Huế, Đà Nẵng, Đồng Tháp (chân trang không ghi hoặc trang lỗi); Gia Lai đã chép 25/12/2026; Phú Thọ (chỉ có địa chỉ Phòng Tham mưu); Nghệ An, Quảng Trị (không ghi phường); Khánh Hòa đã chép từ thông báo đấu giá trên cổng Công an tỉnh; TP Hồ Chí Minh (còn ghi quận) |
| Nhiều tỉnh | Trang thông tin điện tử của từng xã (`<xã>.<tỉnh>.gov.vn`) | Trụ sở UBND xã | Đã chép 1.707 xã có địa chỉ đủ chi tiết, từ chân trang hoặc trang giới thiệu, liên hệ; bỏ các trang chỉ ghi tên xã (Quảng Ninh qua `quangninh.gov.vn/donvi/<xã>`). Còn ít hoặc chưa có: Thái Nguyên 0/92 (trang xã không ghi trụ sở), Quảng Ninh 33/54, TP Hồ Chí Minh 10/168 (trang phường có ở `<xã>.hochiminhcity.gov.vn` hoặc `phuong<xã>.gov.vn`, phần lớn chưa truy cập được); An Giang 68/102 (25 trang chỉ ghi tên xã hoặc để "..."), Gia Lai 16/135, Phú Thọ 18/148, Điện Biên 10/45 (trang xã chỉ ghi tên xã hoặc địa giới cũ); Tuyên Quang 44/124 |
| Ninh Bình, Nghệ An, Gia Lai, Hải Phòng, Phú Thọ và các tỉnh còn trống | Thông báo địa chỉ trụ sở Công an cấp xã | Trụ sở Công an xã | Báo có tin Công an Ninh Bình công bố 129 trụ sở nhưng cổng `congan.ninhbinh.gov.vn` không đăng danh sách; các tỉnh khác chưa thấy văn bản trên trang nhà nước. Danh sách trên trang công ty luật, trang tổng hợp không dùng |
| Hà Tĩnh | Quyết định 1923/QĐ-UBND ngày 29/7/2026 | Tên thôn, tổ dân phố | Đã đối chiếu 41 tên còn lại tại Xuân Lộc, Việt Xuyên, Sông Trí. STT 167 ghi thôn Đồng Bình. Tiếp tục tìm nghị quyết gốc về các thôn cũ hợp thành. |
| Lào Cai | Danh sách đầy đủ 1.609 thôn, tổ dân phố (1.377 thôn, 232 tổ dân phố) sau sắp xếp; QĐ 3453/QĐ-UBND ngày 24/9/2026 (1.408 thôn vùng DTTS và miền núi) | Tên thôn còn thiếu | Bảng tổng hợp có 1.572 dòng (233 tổ dân phố, 1.339 thôn, bản): thiếu khoảng 38 thôn ở các xã, chưa biết xã nào. Bảng lấy từ danh sách thôn vùng DTTS (QĐ 871/QĐ-BDTTG), có thể sót thôn không thuộc vùng này. Chưa tìm thấy phụ lục trên laocai.gov.vn (tìm 23/12/2026) |
| Phú Thọ | Công báo Phú Thọ (`congbao.phutho.gov.vn`, văn bản bảng tổng hợp ghi); Phương án 228/PA-UBND ngày 10/6/2026 | Tên thôn còn thiếu | Bảng tổng hợp có 3.052 dòng; con số chốt là 3.071 (báo Nhân Dân 21/12/2026, kỳ họp HĐND tỉnh cuối năm; trước đó 3.082 theo phương án 10/6/2026, 3.070 theo sơ kết tháng 8/2026): thiếu 19, chưa biết xã nào. Trang công báo không kết nối được từ máy chạy (23/12/2026) |
| Cả nước | Nghị quyết HĐND xã, quyết định UBND tỉnh và phụ lục sau sắp xếp | Tên thôn, tổ dân phố | Còn 29.780 dòng tạm ở 31 tỉnh, thành. Xem [kết quả ngày 24/12](doi-chieu-thon-2026-12-24.md) và [bảng đối chiếu](../data/villages/audit.csv). Ghi chú các nguồn `gs-thon-*` phản ánh lần nhập ban đầu, không phải số còn chờ. Ở Lai Châu còn 5 tên khác phụ lục. Rà Ia Mơ và tiếp tục tìm nguồn Hà Nội theo từng xã do liên kết của bảng ban đầu dẫn tới Cao Bằng. |
| Vĩnh Long | [Phụ lục Quyết định 4834/QĐ-UBND](https://cdn.thuvienphapluat.vn/uploads/laodongtienluong/20230301/NPKP/03082026/PL-QD-4834.pdf) và văn bản tổng kết sắp xếp | Tổng ấp, khóm, khu phố trước và sau sắp xếp | Đã đếm 1.496 dòng tại 124 xã, phường, còn 3 tên tạm. Cần nguồn tổng kết cấp tỉnh để ghi tổng trước và sau cùng trạng thái hoàn thành. |
| Thuế (nhiều tỉnh) | Trang "Địa chỉ cơ quan Thuế" trên `<tỉnh>.gdt.gov.vn` | Thuế cơ sở | 171/350 chưa có: trang còn ghi Chi cục Thuế (tổ chức cũ), địa chỉ cũ hoặc để trống. Lạng Sơn để trống cả Thuế tỉnh |

## Đã xem, không dùng được

Ghi lại để khỏi tìm lại. Nếu có bản mới ghi theo địa giới mới thì dùng được.

| Tỉnh | Nguồn | Lý do |
|---|---|---|
| TP Hồ Chí Minh | Danh sách trụ sở 168 phường, xã (tphcm.chinhphu.vn, 26/6/2025) | Địa chỉ ghi phường, quận cũ (ví dụ "TP. Thủ Đức") |
| Ninh Bình | Trụ sở 129 xã, phường mới (trang Hội LHPN tỉnh) | Chỉ ghi "Trụ sở xã X (cũ)", không có địa chỉ |
| Gia Lai | Báo Tuổi Trẻ 3/7/2025 | Trụ sở cấp xã chỉ ghi tên trụ sở cũ |
| Nhiều tỉnh | Danh bạ công an trên trang công ty luật | Không phải nguồn nhà nước; địa chỉ theo quận, huyện cũ |

## Địa chỉ UBND xã lệch giữa các nguồn

Văn bản năm 2025 và chân trang trang thông tin điện tử của chính xã (đọc 23/12/2026) ghi khác nhau.
Dữ liệu đang giữ địa chỉ theo văn bản; cần gọi điện hoặc tìm văn bản mới để biết trụ sở đã chuyển hay chưa.

| Xã | Văn bản | Trang của xã |
|---|---|---|
| 05986 Tam Thanh | số 759 Trần Đăng Ninh, phường Tam Thanh (`ls-ubnd-65-2025`) | Số 750, khối Hoàng Tân, phường Tam Thanh, tỉnh Lạng Sơn (https://tamthanh.langson.gov.vn) |
| 06124 Na Sầm | khu 3, xã Na Sầm (`ls-ubnd-65-2025`) | Khu 2, xã Na Sầm, tỉnh Lạng Sơn (https://nasam.langson.gov.vn) |
| 06172 Hoàng Văn Thụ | thôn Tà Lài, xã Hoàng Văn Thụ (`ls-ubnd-65-2025`) | thôn Tân Mỹ, xã Hoàng Văn Thụ, tỉnh Lạng Sơn (https://hoangvanthu.langson.gov.vn) |
| 06436 Thiện Tân | thôn Lân Luông, xã Thiện Tân (`ls-ubnd-65-2025`) | Thôn Đồng Tiến, xã Thiện Tân, tỉnh Lạng Sơn (https://thientan.langson.gov.vn) |
| 06475 Bằng Mạc | thôn Làng Giang, xã Bằng Mạc (`ls-ubnd-65-2025`) | Thôn Gia Lộc, xã Bằng Mạc, tỉnh Lạng Sơn (https://bangmac.langson.gov.vn) |
| 20320 Hòa Vang | thôn Dương Lâm 1, xã Hòa Vang (`dn-ubnd-94-2025`) | Số 02, đường Dương Lâm 2, thôn Hòa Phong , xã Hòa Vang, thành phố Đà Nẵng (https://hoavang.danang.gov.vn) |
| 20332 Hòa Tiến | thôn Phú Sơn Tây (Quốc lộ 14B), xã Hòa Tiến (`dn-ubnd-94-2025`) | Quốc lộ 14B, thôn Phú Sơn Bắc, xã Hòa Tiến, thành phố Đà Nẵng (https://hoatien.danang.gov.vn) |
| 20467 Đông Giang | thôn Ngã Ba, Xã Đông Giang (`dn-ubnd-94-2025`) | Thôn Trung Sơn, xã Đông Giang, thành phố Đà Nẵng (https://donggiang.danang.gov.vn) |
| 20494 Bến Hiên | thôn AXờ, xã Bến Hiên (`dn-ubnd-94-2025`) | Thôn Mà Cooih, xã Bến Hiên, thành phố Đà Nẵng (https://benhien.danang.gov.vn) |
| 20542 Phú Thuận | số 204 Đường ĐH4.ĐL, xã Phú Thuận (`dn-ubnd-94-2025`) | Thôn Phú An, xã Phú Thuận, TP. Đà Nẵng (https://phuthuan.danang.gov.vn) |
| 20579 Điện Bàn Đông | số 845 đường Trần Thủ Độ, Khối phố Quảng Lăng B (`dn-ubnd-94-2025`) | Phường Điện Bàn Đông, Thành phố Đà Nẵng (https://dienbandong.danang.gov.vn) |
| 20623 Duy Xuyên | thôn An Hoà, Xã Duy Xuyên (`dn-ubnd-94-2025`) | Thôn Hoà Lâm, xã Duy Xuyên, thành phố Đà Nẵng (https://duyxuyen.danang.gov.vn) |
| 20740 Phước Chánh | thôn 3, xã Phước Chánh (`dn-ubnd-94-2025`) | Thôn Nước Non, xã Phước Chánh, thành phố Đà Nẵng (https://phuocchanh.danang.gov.vn) |
| 20770 Phước Trà | thôn Trà Sơn, xã Phước Trà (`dn-ubnd-94-2025`) | Thôn Sông Trà, xã Phước Trà, thành phố Đà Nẵng (https://phuoctra.danang.gov.vn) |
| 20791 Thăng Bình | số 282 đường Tiểu La, xã Thăng Bình (`dn-ubnd-94-2025`) | 49, Nguyễn Thuật, xã Thăng Bình, Thành phố Đà Nẵng (https://thangbinh.danang.gov.vn) |
| 20794 Thăng An | thôn Nam Hà, xã Thăng An (`dn-ubnd-94-2025`) | Thôn Hà Bình, xã Thăng An, thành phố Đà Nẵng (https://thangan.danang.gov.vn) |
| 20908 Trà Liên | thôn Định Yên, xã Trà Liên (`dn-ubnd-94-2025`) | Thôn Phương Đông, Xã Trà Liên, Thành Phố Đà Nẵng (https://tralien.danang.gov.vn) |
| 20929 Trà Giáp | thôn 2, xã Trà Giáp (`dn-ubnd-94-2025`) | Thôn 1, Xã Trà Giáp, thành phố Đà Nẵng (https://tragiap.danang.gov.vn) |
| 20941 Trà Tập | thôn 1, Xã Trà Tập (`dn-ubnd-94-2025`) | thôn 6 Xã Trà Tập,Thành phố Đà Nẵng (https://tratap.danang.gov.vn) |
| 20944 Nam Trà My | thôn 1, Xã Nam Trà My (`dn-ubnd-94-2025`) | Thôn Tak Pỏ, Xã Nam Trà My, thành phố Đà Nẵng (https://namtramy.danang.gov.vn) |
| 20965 Núi Thành | khối 3, xã Núi Thành (`dn-ubnd-94-2025`) | Số 184 Lê Thánh Tông, Thôn Thành Long, Xã Núi Thành (https://nuithanh.danang.gov.vn) |
| 20977 Đức Phú | thôn Thuận Yên Đông, xã Đức Phú (`dn-ubnd-94-2025`) | Thôn Thuận Đông, Xã Đức Phú, TP Đà Nẵng (https://ducphu.danang.gov.vn) |
| 20984 Tam Anh | thôn Nam Định, xã Tam Anh (`dn-ubnd-94-2025`) | Thôn Mỹ Sơn, Xã Tam Anh, Thành phố Đà Nẵng (https://tamanh.danang.gov.vn) |

## Địa chỉ ghi tên xã, phường cũ, đã bỏ (25/12/2026)

`validate.py` nay báo lỗi khi địa chỉ nêu tên xã, phường, đặc khu không có trong danh mục hiện hành của tỉnh (tên cũ chỉ được ghi kèm chữ "cũ" để chỉ đường). Rà lại toàn bộ dữ liệu: sửa 11 dòng chỉ viết khác danh mục (ví dụ Kì Lừa → Kỳ Lừa, Đắk Ơ → Đăk Ơ, Tân Quán → Tân Quan) và bỏ địa chỉ của các dòng dưới đây. Dòng không còn thông tin nào thì bỏ hẳn. Cần nguồn mới ghi theo địa giới sau 1/7/2025.

| Mã cơ quan | Xã, phường | Địa chỉ trong nguồn | Nguồn |
|---|---|---|---|
| 00340-hcc-1 | Yên Sở | Số 8 Ngõ 6 Bùi Huy Bích, Phường Thịnh Liệt | `hn-ttpvhcc-2025` |
| 00565-hcc-1 | Gia Lâm | Số 3 đường Phan Xích, xã Tân Hội | `hn-ttpvhcc-2025` |
| 04136-hcc-1 | Tà Hộc | Tiểu khu 8, xã Nà Bó | `sl-tru-so-75-2025` |
| 04136-ubnd-1 | Tà Hộc | Tiểu khu 8, xã Nà Bó | `sl-tru-so-75-2025` |
| 04960-hcc-1 | Liên Sơn | Xóm Rậm, xã Cư Yên | `pt-ttpvhcc-148-2025` |
| 06196-cong_an-1 | Ba Sơn | Thôn Bản Vàng, Xã Cao Lâu | `ls-ca-65-2025` |
| 06856-hcc-1 | Lục Hồn | Thôn Nà Khau, xã Đồng Tâm | `qni-ttpvhcc-152-2025` |
| 08218-hcc-1 | Chí Tiên | Khu 5 xã Thanh Hà | `pt-ttpvhcc-148-2025` |
| 10126-hcc-1 | Bình Minh | Số 01, Đường Bờ Sông, Thôn Mùi, xã Bích Hòa | `hn-ttpvhcc-2025` |
| 11506-hcc-1 | Lê Ích Mộc | Tổ dân phố 2, phường Quảng Thanh | `hp-ttpvhcc-2025` |
| 16774-hcc-1 | Mường Quàng | Bản Mòng 1, xã Cắm Muộn | `na-ttpvhcc-513-2025` |
| 16939-hcc-1 | Thái Hòa | Số 70, đường Chu Huy Mân, phường Hoa Hiếu | `na-ttpvhcc-513-2025` |
| 17287-hcc-1 | Tiên Đồng | Xóm Tiến Đồng, xã Đồng Văn | `na-ttpvhcc-513-2025` |
| 21136-hcc-1 | Cà Đam | Thôn Trường Giang, xã Trà Tân | `qng-ttpvhcc-391-2025` |
| 21343-hcc-1 | Sơn Tây Hạ | Thôn Xà Ruông, xã Sơn Tinh | `qng-ttpvhcc-391-2025` |
| 23128-hcc-1 | Hàm Kiệm | Thôn Phú Lộc, xã Hàm Cường | `ld-ttpvhcc-2025` |
| 24760-hcc-1 | Quảng Tín | Thôn 4, xã Đắk Sin | `ld-ttpvhcc-2025` |
| 25292-hcc-1 | Lộc Quang | ấp Vẻ Vang, xã Lộc Phú | `dni-hcc-95-2025` |
| 25645-hcc-1 | Hòa Thành | Số 430 khu phố Long Chí, phường Long Thành Trung | `tn-ttpvhcc-2025` |
| 25663-hcc-1 | Phước Thạnh | Quốc lộ 22B, ấp Giữa, xã Hiệp Thạnh | `tn-ttpvhcc-2025` |
| 25666-hcc-1 | Truông Mít | Ấp 7, xã Bàu Đồn | `tn-ttpvhcc-2025` |
| 25672-cong_an-1 | Gia Lộc | đường Hương lộ 1, ấp Suối Cao A, xã Phước Đông | `tn-ca-96-2025` |
| 25672-hcc-1 | Gia Lộc | Khu phố Suối Cao A, xã Phước Đông | `tn-ttpvhcc-2025` |
| 25729-hcc-1 | Phước Chỉ | Ấp Bình Hòa, xã Phước Bình | `tn-ttpvhcc-2025` |
| 26188-hcc-1 | Tân Triều | đường 768, ấp 2, xã Thạnh Phú | `dni-hcc-95-2025` |
| 26347-hcc-1 | Xuân Đường | ấp 3, xã Thừa Đức | `dni-hcc-95-2025` |
| 26485-hcc-1 | Nhơn Trạch | đường Phạm Văn Thuận, ấp Xóm Hố, xã Phú Hội | `dni-hcc-95-2025` |
| 27775-hcc-1 | Tuyên Bình | Ấp 1, xã Vĩnh Bình | `tn-ttpvhcc-2025` |
| 31753-hcc-1 | Mỹ Quới | Ấp Vĩnh Thuận, phường Vĩnh Quới | `ct-ttpvhcc-2025` |
| 32002-hcc-1 | An Xuyên | Số 07, Đường số 2, Khu Dân cư Phường 2 | `cm-ttpvhcc-2025` |
| 32014-hcc-1 | Lý Văn Lâm | Số 01, đường Nguyễn Tất Thành, Phường 8 | `cm-ttpvhcc-2025` |
| 32041-hcc-1 | Hòa Thành | Ấp Bùng Binh 1, xã Hòa Tân | `cm-ttpvhcc-2025` |
| 32069-hcc-1 | Biển Bạch | Ấp Kinh 6, xã Tân Bằng | `cm-ttpvhcc-2025` |
| 96-hcc-1 | cấp tỉnh | Tầng 1, tầng 2, Tòa nhà Viettel, số 298, đường Trần Hưng Đạo, Phường 5 | `cm-ttpvhcc-2025` |

## Giá trị mẫu ở chân trang xã, đã bỏ (25/12/2026)

Cùng một số điện thoại hoặc địa chỉ thư xuất hiện ở chân trang của các xã không liên quan, nhiều khả năng là giá trị mẫu của giao diện. Không xác định được thuộc xã nào nên bỏ ở mọi xã có trùng, ghi lại ở cột `notes`.

| Tỉnh | Xã, phường | Trường |
|---|---|---|
| Hưng Yên | Trần Lãm, Đông Tiền Hải, Hưng Phú | điện thoại 02213 863.542 |
| Quảng Ngãi | Thanh Bồng, Trà Câu, Nguyễn Nghiêm | điện thoại 02553856504 |
| Lâm Đồng | Quảng Hòa, Quảng Trực | điện thoại 02633.816.888 |
| Lâm Đồng | Đạ Tẻh 2 | thư ubnddateh@lamdong.gov.vn (của xã Đạ Tẻh) |
| Đồng Nai | Tân Tiến, Tân Triều | thư ubnd-tt@dongnai.gov.vn |
| Đồng Nai | Xuân Đông, Xuân Định | thư ubnd-xd@dongnai.gov.vn |
| Hà Tĩnh | Hương Xuân | địa chỉ "Thôn Phú phong, xã Hương Khê" (tên xã khác) |
| Quảng Ngãi | Sơn Hạ | địa chỉ "Số 536 đường 17 tháng 3 - xã Sơn Hà" (tên xã khác) |
| Đắk Lắk | Ea Kao | địa chỉ "358 Lê Duẩn - Thành phố Buôn Ma Thuột" (địa giới cũ) |

## Trang xã chỉ ghi tên xã (rà 25/12/2026)

Đọc chân trang của các xã còn thiếu trụ sở UBND (đọc qua công cụ đọc web vì cổng tỉnh không vào được trực tiếp):
- Nghệ An: 102 trang. Không trang nào ghi thôn, số nhà hay đường; chỉ "xã X, tỉnh Nghệ An" hoặc chân trang chưa cập nhật. Chưa nạp.
- Gia Lai: 119 trang. Chỉ 8 trang ghi địa chỉ đủ chi tiết (đã nạp). Nhiều trang còn giá trị mẫu "(0256).3822XXX – 08056XX", "banbientap@.gov.vn".
- Huế: 23 trang chỉ ghi "P./X.<tên>, TP.Huế".
- Tuyên Quang: chân trang để trống "Trụ sở:", "Điện thoại:".
- Thái Nguyên: 90 trang. 47 trang ghi thôn, xóm, tổ hoặc số nhà (đã nạp); số còn lại chỉ ghi "Xã/Phường X, Tỉnh Thái Nguyên". Số điện thoại phần lớn là di động, không chép.
- Cần Thơ, Điện Biên: đọc thêm 29 trang, nạp 16. An Lạc Thôn (Cần Thơ) ghi "thị trấn An Lạc Thôn" nên không nạp; Mường Nhé, Nậm Kè, Sáng Nhè còn giá trị mẫu "............".
- Cao Bằng, Lào Cai, Tây Ninh: trang xã trả "Request Rejected"; Phú Thọ, Bắc Ninh, Ninh Bình, Khánh Hòa, Đồng Tháp: lỗi 503; Quảng Ninh: không phân giải được tên miền; Lâm Đồng, Đồng Nai: chân trang chỉ ghi tên tỉnh hoặc tên đơn vị.
- Thanh Hóa: 85 trang. Chân trang chỉ ghi "UBND Xã X" hoặc "Xã X, tỉnh Thanh Hóa"; không nạp. 7 trang lỗi 503, quá dung lượng hoặc 404.

## Trung tâm Phục vụ hành chính công cấp tỉnh chưa nạp (rà 25/12/2026)

| Tỉnh | Đã thấy | Vì sao chưa nạp |
|---|---|---|
| Huế | Phụ lục Quyết định 1097/QĐ-UBND ngày 19/4/2025 ghi "Số 01 Lê Lai, P. Vĩnh Ninh, TP. Huế" | Văn bản trước 1/7/2025, ghi phường cũ; bản ghi "phường Thuận Hoá" chỉ thấy trên luatvietnam.vn |
| An Giang | "Số 05 đường Mậu Thân, phường Rạch Giá"; cơ sở 2 "số 05 đường Lê Triệu Kiết, phường Long Xuyên" | Chỉ thấy trên thuvienphapluat.vn; chưa thấy văn bản của tỉnh |
| Cà Mau | Thông báo 75/TB-UBND năm 2025 | Chưa tìm được bản gốc |
| Đồng Tháp | Công văn 44/UBND-HCC ngày 27/6/2025; Công văn 1888/UBND-KSTT ngày 24/11/2025 | Chưa tìm được bản gốc |
| Đắk Lắk | Công văn 9501/UBND-PVHCC, 05110/UBND-PVHCC | Không ghi địa chỉ Trung tâm |
| Ninh Bình | hanhchinhcong.ninhbinh.gov.vn | Trang trả lỗi 503 |

## Công an cấp tỉnh chưa nạp (rà 25/12/2026)

| Tỉnh | Đã thấy | Vì sao chưa nạp |
|---|---|---|
| TP Hồ Chí Minh | "268 Trần Hưng Đạo, phường Nguyễn Cư Trinh, Quận 1"; một số đơn vị ở "258 Trần Hưng Đạo, phường Cầu Ông Lãnh" | Chỉ thấy trên trang công ty luật, tổng hợp; địa chỉ cũ hoặc là của đơn vị trực thuộc |
| Đà Nẵng | "Số 80 Lê Lợi, quận Hải Châu" | Chỉ thấy trên luatduonggia.vn, ghi quận cũ |
| Huế (đã nạp 25/12/2026) | Thông báo thay đổi trụ sở của Công an thành phố Huế (ảnh trên congan.hue.gov.vn, 2/2026): trụ sở chính đường Võ Chí Công, phường Vỹ Dạ | Danh sách trụ sở 40 công an xã, phường đã đọc bằng trình duyệt và nạp (xem bảng trên) |
| Nghệ An | "148 Lê Hồng Phong, phường Trường Thi, TP. Vinh" | Ghi phường, thành phố cũ; các quyết định trên congan.nghean.gov.vn không ghi trụ sở |

## Bài Tuổi Trẻ đăng lại danh sách trụ sở xã (rà 25/12/2026)

| Tỉnh | Bài | Đã nạp | Không nạp |
|---|---|---|---|
| Huế | Tên gọi và trụ sở UBND 40 xã, phường (27/6/2025) | 21 UBND xã chưa có | Quảng Điền ghi "(thị trấn Sịa cũ)"; Dương Nỗ báo viết "Dương Nổ". Lệch với trang xã (giữ trang xã): Thuận Hóa "Số 1 Lê Viết Lượng", Phú Lộc "Số 134 Lý Thánh Tông", A Lưới 4 "Thôn Chi Lanh-A Rom", A Lưới 5 "Thôn Pa Hy" |
| Thái Nguyên | Địa chỉ TTPVHCC và đường dây nóng (29/6/2025) | 75 TTPVHCC xã | 5 dòng ghi thị trấn; 6 dòng ghi xã, phường cũ (Hà Hiệu, Cái Đan, Bản Ngoại, Cù Vân, Ba Hàng) hoặc viết sai tên ("Gian Sàng"); Văn Lăng ghi "xã Văn Lang"; Vạn Xuân ghi "Trung tâm hành chính mới phường Nam Tiến"; La Hiên, Điềm Thụy viết khác mẫu |
| Lào Cai | Địa chỉ, trụ sở làm việc các xã, phường (1/7/2025) | 16 UBND, 6 TTPVHCC | Bảng có ô gộp; dòng ghi nhiều điểm, còn ghi huyện Bảo Yên, thị trấn |
| Phú Thọ | Tên gọi, địa chỉ trụ sở 148 xã, phường (26/6/2025) | 19 UBND | Phần lớn chỉ ghi "Trụ sở xã X (cũ)" |
| Ninh Bình | Địa chỉ trụ sở 129 xã, phường (3/7/2025) | 0 | Mọi dòng ghi "Trụ sở xã X (cũ)" |
| Quảng Trị | Địa chỉ trụ sở, tên gọi phường xã (29/6/2025) | 0 | Ghi "Trụ sở đặt tại UBND xã X (cũ)" |
| Thanh Hóa | Tên gọi, địa chỉ trụ sở 166 xã, phường (25/6/2025) | 0 | Danh sách là ảnh, không có chữ |
| Đắk Lắk | Bài Tuổi Trẻ tên gọi xã phường mới (25/6/2025); thông báo UBND TP Buôn Ma Thuột 27/6/2025 (PLO) | 3 TTPVHCC phường (Buôn Ma Thuột, Tân Lập, Thành Nhất) | Bài tỉnh không ghi trụ sở xã; Ea Kao ghi "thôn 3, xã Ea Kao" trong khi đơn vị mới là phường; Tân An, Hòa Phú tả theo xã cũ |
| Quảng Trị | Danh sách kèm Công văn 72/TTPVHCC ngày 28/6/2025 (ảnh trên báo Đại biểu Nhân dân 3/7/2025) | 14 TTPVHCC xã, phường | Phần lớn xã chỉ ghi "Trụ sở UBND xã X"; Ba Đồn ghi "Phường Bồn"; số điện thoại là số di động của lãnh đạo kèm tên |
| Đồng Tháp | Đồ họa "Địa chỉ, đường dây nóng 103 Trung tâm Phục vụ hành chính công" (báo Đại biểu Nhân dân 7/7/2025) | TTPVHCC tỉnh (2 cơ sở), 90 xã, phường | 8 dòng ghi tên xã cũ hoặc viết sai ("Thưởng Lạc", "xã Tân Bình", "xã Mỹ Tân"...); 4 dòng ghi "Phường 1/2", thị trấn, huyện |
| Ninh Bình | Danh sách địa chỉ trụ sở 129 Công an cấp xã kèm địa chỉ UBND xã (ảnh trên báo Đại biểu Nhân dân 2/7/2025) | 96 công an xã, 67 UBND xã chưa có | Dòng còn ghi "cũ", thị trấn, huyện, Nam Định, Trực Ninh; dòng ghi nhiều cơ sở (Phủ Lý, Hà Nam, Châu Sơn, Duy Tiên...); "Kim Thnah", "xã Giao Long", "xã Giao Nhân". UBND đã có từ trang xã (2026) phần lớn lệch với bảng 2025: giữ trang xã |
| Hà Tĩnh | Địa điểm làm việc tạm thời của Công an 69 xã, phường (ảnh trên báo Đại biểu Nhân dân 2/7/2025) | 69 công an xã | Mỗi dòng mở đầu bằng "Trụ sở ... (cũ)": chỉ chép phần địa chỉ theo địa giới mới, phần còn lại vào notes |
| Hải Phòng | Báo Hải Phòng "Địa chỉ cụ thể của công an 114 xã, phường, đặc khu" (8/7/2025) | 109 công an xã | Thành Đông, Thiên Hương còn ghi "(cũ)"; Thạch Khôi bị cắt ("phường Thạch"); Quyết Thắng viết "Quết Thắng"; Nam Đồ Sơn ghi địa chỉ ở phường Dương Kinh |
| Đồng Tháp | Báo Ấp Bắc "Địa chỉ và số điện thoại 102 Công an xã, phường" (9/7/2025) | 98 công an xã | Ba Sao, Mỹ Hiệp, Thanh Hòa chỉ ghi tên xã, phường; Tân Phú Trung ghi thêm "(trụ sở: ấp Tân Phú...)" |
| Cao Bằng | Danh sách trụ sở 56 xã, phường kèm Thông báo 1826/TB-UBND ngày 20/6/2025 (ảnh trên báo Cao Bằng 29/6/2025) | 0 | Mọi ô ghi "Trụ sở UBND phường/xã X, thành phố/huyện Y" theo địa giới cũ |
| Vĩnh Long | Đồ họa "Địa chỉ trụ sở và số điện thoại đường dây nóng của TTPVHCC cấp tỉnh, cấp xã" (báo Vĩnh Long 4/7/2025, ảnh đã chỉnh) | 123 TTPVHCC xã | Lục Sĩ Thành: báo viết "Lục Sỹ Thành" |
| An Giang | Trang "Thông tin đơn vị", "Giới thiệu", "Danh bạ" của 34 xã còn thiếu trụ sở (25/12/2026) | 3 UBND (Bình Đức, Long Xuyên, Thạnh Lộc) | 31 trang không ghi địa chỉ trụ sở |
| Hải Phòng, Quảng Ngãi, Quảng Trị, Hưng Yên, Huế | Trang chủ và trang "Giới thiệu", "Liên hệ", "Cơ cấu tổ chức" của 198 xã còn thiếu trụ sở UBND (25/12/2026) | 1 UBND (Mao Điền) | Phần lớn không ghi địa chỉ; Bến Hải, Cồn Tiên ghi huyện Gio Linh; Quảng Điền, Dương Nỗ ghi "158 Nguyễn Huệ - Huế" (trụ sở chung); Sơn Hạ ghi xã Sơn Hà |
| Hưng Yên | Thông báo địa chỉ tiếp nhận, giải quyết TTHC của Công an tỉnh (PDF trên `congan.hungyen.gov.vn`), mục II.2 cấp xã | 51 công an xã | Bảng PDF trích chữ bị xáo trộn; bỏ dòng ghi nhiều cơ sở, tên đơn vị và địa chỉ không liền nhau, còn ghi tỉnh/xã cũ, hoặc chữ ô khác xen vào (Kiến Xương). |
| Sơn La | Thông báo địa chỉ trụ sở làm việc, tiếp công dân của Công an các xã, phường (PDF trên `congan.sonla.gov.vn`, 4/7/2025) | 73 công an xã | Sốp Cộp ghi "huyện Sốp Cộp"; Mộc Châu ghi "phường Mộc Lỵ". Không chép số di động của trưởng công an |
| Lai Châu, Tuyên Quang | Danh sách điểm thu nhận hồ sơ căn cước trên cổng Công an tỉnh (Lai Châu 16/12/2025; Tuyên Quang 3/7/2025) | 36 + 34 công an xã | Tuyên Quang chỉ liệt kê khoảng 35 điểm; số điện thoại là số di động, không chép. Huế, An Giang, Quảng Trị: trang danh bạ công an cấp xã dựng bằng JavaScript, cần đăng nhập hoặc không tải được |
| Nghệ An, Cần Thơ | Danh sách điểm thu nhận căn cước trên cổng Công an tỉnh, thành phố (7/2025) | 46 công an xã Nghệ An; 5 Cần Thơ (bài "Bổ sung 05 điểm") | Nghệ An: bỏ dòng ghi sai tên xã ("Cong Cuông"); phần "Trụ sở ... (cũ):" chép vào notes. Cần Thơ: bài gốc 33 điểm ngày 1/7/2025 chưa tìm thấy trên cổng |
| Gia Lai | Báo Công Thương 8/8/2025 "Chi tiết địa chỉ, trụ sở làm việc của 135 xã, phường tỉnh Gia Lai" | 101 UBND xã chưa có nguồn nhà nước | Bỏ 6 dòng chỉ ghi tên xã, 3 dòng ghi sai tên xã (Đak Sơme, Ia Krăi, Ia Hdreh). Xã đã có địa chỉ từ trang xã giữ nguyên (nguồn nhà nước ưu tiên); lệch: Cát Tiến: trang xã "Thôn Cát Hải Nam, xã Cát Tiến"; Công Thương "Thôn Tân Thanh, xã Cát Tiến"; Đề Gi: trang xã "Thôn Gia Thạnh, xã Đề Gi"; Công Thương "Thôn Gia Lạc, xã Đề Gi"; Hòa Hội: trang xã "thôn Cát Hanh, xã Hòa Hội"; Công Thương "Thôn Vĩnh Trường, xã Hòa Hội"; An Vinh: trang xã "Thôn 3, xã An Vinh"; Công Thương "Thôn 2 An Dũng, xã An Vinh"; Kbang: trang xã "Số 48, đường Trần Hưng Đạo, thôn 7, xã Kbang"; Công Thương "153 Quang Trung, xã Kbang"; Kon Gang: trang xã "Thôn Ktu, xã Kon Gang"; Công Thương "Thôn Tam Điệp, xã Kon Gang" |
| Phú Thọ | Danh sách TTPVHCC cấp tỉnh, cấp xã (PDF của UBND tỉnh, 28/6/2025) | Email công vụ của 99 TTPVHCC xã | 44 xã chưa có TTPVHCC: nguồn chỉ ghi tên xã, còn ghi thị trấn, huyện, hoặc ghi trụ sở ở xã khác; không nạp. Số điện thoại là di động của giám đốc, không chép |
| An Giang (rà lại 25/12/2026) | Báo Công Thương 8/8/2025 "Thông tin chi tiết về địa chỉ 102 xã, phường và 3 đặc khu" | 0 | Phần lớn chỉ tả trụ sở theo tòa nhà cũ ("UBND huyện X cũ") |
| Lào Cai | Báo Lào Cai 2/7/2025 "Bộ máy - trụ sở làm việc 99 xã, phường" (ảnh bảng) | 39 UBND, 88 TTPVHCC xã | Không chép tên lãnh đạo. Bỏ: Khánh Yên (ghi xã Khánh Yên Hạ cũ), Mường Khương UBND (ô trống), Trạm Tấu/Phình Hồ/Mường Lai (ghi tên xã khác: Pá Lau, Làng Nhì, Vĩnh Lạc), Phong Dụ Thượng ("Thông Làng Chạng"). Xã đã có UBND từ nguồn nhà nước giữ nguyên; lệch rõ: Hợp Thành, Tằng Loỏng, Bắc Hà, Bản Xèo, Y Tý, Bảo Yên, Bảo Hà, Dương Quỳ, Minh Lương, Văn Chấn, Gia Hội, Khánh Hòa, Yên Bái (báo ghi thôn/tổ khác) |
| Quảng Ngãi, Thái Nguyên, Lào Cai (công an xã) | Tìm thông báo trụ sở công an xã (25/12/2026) | 0 | Chỉ thấy trên trang công ty luật; bài Người Quan sát về trụ sở 96 xã Quảng Ngãi trả 403 |
| Quảng Ngãi (rà lại 25/12/2026) | Người Quan sát 28/6/2025 (theo VietNamNet) "Chi tiết tên gọi, trụ sở 96 xã, phường, đặc khu" | 0 | Cột trụ sở chỉ tả tòa nhà cũ ("UBND xã Phổ Văn", "Huyện ủy Tư Nghĩa (cũ)") |
| Quảng Ninh (nạp 25/12/2026) | Thông báo 166/TB-UBND ngày 10/7/2025 về trụ sở 54 xã, phường, đặc khu (bản quét ở mục Văn bản chỉ đạo của `quangninh.gov.vn`, phụ lục có cả trụ sở công an xã) | 23 UBND, 49 công an | Bỏ địa chỉ còn tả theo đơn vị, trụ sở cũ ở giữa: Tuần Châu UBND (phường Đại Yên cũ), Bãi Cháy (phường Bãi Cháy cũ), Cao Xanh (phường Hà Khánh cũ), Mông Dương (2 cơ sở, trụ sở cũ). Quảng La: dòng công an ghi "Công an xã Dân Chủ", không chép; Vân Đồn không có dòng công an. 29 UBND lệch hoặc viết khác trang xã đã nạp (giữ trang xã); lệch rõ: Vàng Danh, Hiệp Hòa, Việt Hưng, Hà Tu, Hạ Long, Hải Hòa, Kỳ Thượng, Quảng Hà, Móng Cái 3, Cô Tô |
| An Giang | Danh bạ công an cấp xã `congan.angiang.gov.vn/cong-an-cap-xa` | 0 | Trả 403 (cả curl và công cụ đọc web); mở bằng trình duyệt (25/12/2026) thì trang đòi đăng nhập, cả trang danh bạ `cong-an-cap-huyen` |
| Huế (nạp 25/12/2026) | Thông báo địa chỉ trụ sở làm việc, địa điểm tiếp nhận thủ tục hành chính của 40 công an xã, phường (congan.hue.gov.vn, 30/6/2025; đọc bằng trình duyệt) | 39 công an | Dương Nỗ: nguồn ghi "phường Dương Nổ", không nạp. Phần "(trụ sở ... cũ)" đưa vào ghi chú; địa điểm tiếp nhận thủ tục hành chính khác ghi ở ghi chú |
| Huế (nạp 25/12/2026) | Thông báo 232/TB-UBND ngày 25/6/2025, phụ lục địa điểm TTPVHCC (docx trên thuyxuan.hue.gov.vn); Thông báo 237/TB-UBND ngày 28/6/2025 (bảng trên hue.gov.vn, đọc bằng trình duyệt) | 39 TTPVHCC xã và TTPVHCC thành phố; 11 UBND (có Dương Nỗ) | TTPVHCC Dương Nỗ ghi "Phường Dương Nổ", không nạp. TB 237 bỏ Vỹ Dạ ("Phường Vĩ Dạ"), Hương Thủy ("phường Thủy Châu"). 27 UBND lệch trang xã, giữ trang xã; lệch rõ: Phú Bài "Số 903 Nguyễn Tất Thành" (trang xã 1297), Khe Tre "Số 188" (189), Phú Vang "Tổ dân phố Hòa Đa Tây", A Lưới 2 "Tổ dân phố 4", A Lưới 4 "Thôn Chi Lanh-A Rom" (A Đớt), A Lưới 5 "Thôn Pa Hy" (Hồng Hạ 1), Bình Điền "Thôn Phú Lợi", Chân Mây - Lăng Cô "Thôn Bình An 2" |
| Thái Nguyên (nạp 25/12/2026) | Thông báo 106/TB-UBND ngày 28/6/2025 (PDF trên storage-vnportal của tỉnh, đính kèm bài trên bqlkcn.thainguyen.gov.vn) | 2 điểm tiếp nhận TTPVHCC tỉnh | Không chép số di động của giám đốc. Chưa tìm được Thông báo 42/TB-UBND ngày 7/8/2025: tìm kiếm trên thainguyen.gov.vn không trả kết quả |
| Hà Nội, Cao Bằng (UBND tỉnh) | Chân trang `hanoi.gov.vn` ("Chịu trách nhiệm chính: Văn phòng UBND thành phố Hà Nội. Địa chỉ: Số 12 Lê Lai, phường Hoàn Kiếm"); chân trang `caobang.gov.vn` ("Khu đô thị mới, phường Thục Phán", ngay sau dòng Chánh Văn phòng UBND tỉnh) | 0 | Địa chỉ ghi cho Văn phòng UBND, đơn vị chịu trách nhiệm cổng, không ghi là trụ sở UBND; chưa nạp, cần người đóng góp quyết |
| Quảng Ninh (UBND tỉnh) | Chân trang `quangninh.gov.vn` | 0 | Chỉ ghi cơ quan chủ quản, không ghi địa chỉ |
| Công an tỉnh (rà lại 25/12/2026) | Chân trang `congan.<tỉnh>.gov.vn` | Gia Lai ("01A Trần Phú, Phường Quy Nhơn") | Phú Thọ chỉ có Phòng Tham mưu; Nghệ An "Số 7, Trường Thi, Nghệ An" (không ghi phường); Quảng Trị "Đường Nguyễn Văn Linh - Đồng Hới" (không ghi phường); TP.HCM chỉ có các phòng, còn ghi quận; Đà Nẵng, Quảng Ngãi, Đồng Tháp không ghi |
| Thuế Lai Châu, Lạng Sơn | Trang "Địa chỉ cơ quan Thuế" trên `laichau.gdt.gov.vn`, `langson.gdt.gov.vn` (25/12/2026) | 0 | Lai Châu chỉ có số điện thoại các phòng, không có địa chỉ; Lạng Sơn báo "Invalid configuration" |
| TTPVHCC tỉnh: Điện Biên, Ninh Bình, Hà Tĩnh, Gia Lai, Đắk Lắk, Lâm Đồng | Trang `hcc.`, `ttpvhcc.`, `dichvucong.<tỉnh>.gov.vn` (25/12/2026) | 0 | Ninh Bình còn ghi "Phường Ninh Khánh - Thành phố Ninh Bình"; các trang khác không mở được hoặc không ghi địa chỉ |
| Quảng Trị | Danh sách trụ sở công an cấp xã | 0 | Chỉ thấy trên thuviennhadat.vn; chưa tìm được bản gốc trên trang nhà nước |
| Thanh Hóa | Công văn 1179/VP-HCKSTTHC ngày 24/6/2025 của Văn phòng UBND tỉnh (PDF đăng kèm bài Báo Thanh Hóa 28/6/2025) | 160 xã, phường (162 điểm) | Không chép tên và số di động của Phó Giám đốc Trung tâm; chỉ chép số máy bàn 02373. Bỏ: Hoằng Lộc (ghi xã Hoằng Thành), Thắng Lợi (xã Tế Thắng), Thăng Bình (xã Thăng Long), Cẩm Tú (xã Cẩm Giang), Hoằng Châu ("xã Hoằng Châu. tỉnh"), Cẩm Thủy ("xã CẩmThủy"). Trung tâm tỉnh giữ theo QĐ 58/2025/QĐ-UBND |
| Thuế cơ sở: Hà Nội, Cần Thơ, Khánh Hòa | Tạp chí Kinh tế - Tài chính (Hà Nội 8/7/2025 theo QĐ 1378/QĐ-CT; Cần Thơ 29/8/2025; Khánh Hòa 20/8/2025) | 22 + 13 + 8 Thuế cơ sở | Hà Nội bỏ Thuế cơ sở 1 (ghi "P.Hoàn Kiêm"), 16 (còn ghi thị xã Sơn Tây), 20 (không ghi xã). QĐ 1378/QĐ-CT chỉ ghi nơi đặt trụ sở đến cấp xã, không đủ chi tiết. Còn thiếu Thuế cơ sở: TP.HCM, Hải Phòng, Nghệ An, Lâm Đồng, Hưng Yên (chỉ ghi phường), Thái Nguyên, Tuyên Quang, Điện Biên, Sơn La, Hà Tĩnh, Lạng Sơn, Lai Châu |
| An Giang | Báo Đại biểu Nhân dân "Chi tiết địa chỉ 102 xã, phường và 3 đặc khu" (2/7/2025) | 0 | Gần như mọi dòng ghi "trụ sở UBND xã X (cũ/hiện nay)"; vài phường có số nhà nhưng tả theo trụ sở cũ |
| Khánh Hòa | Phụ lục Thông báo 253/TB-UBND ngày 27/6/2025 (ảnh trong bài Tuổi Trẻ 28/6/2025) | 0 | Mọi ô ghi "Trụ sở UBND phường/xã X cũ (địa chỉ theo địa giới cũ)" |
| An Giang, Hà Tĩnh | Bài Tuổi Trẻ 25–30/6/2025 | 0 | Chỉ ghi "trụ sở đặt tại xã X hiện nay" |
| Gia Lai (nạp 25/12/2026) | Lao Động "Bình Định công bố 58 địa điểm hành chính cấp xã" (27/6/2025, bảng trong 3 ảnh, đọc bằng trình duyệt); bài Sở Xây dựng Gia Lai dẫn Thông báo 264/TB-UBND ngày 25/6/2025 | 58 TTPVHCC xã (Bình Định cũ), TTPVHCC tỉnh 2 cơ sở | 44 dòng ghi số di động làm đường dây nóng, không chép. Bài Lao Động viết "Hai Bà Trương" cho cơ sở 1, giữ bản của Sở Xây dựng ("Hai Bà Trưng"). Bảng lặp số 19, bỏ số 44 nhưng đủ 58 đơn vị. Quy Nhơn Nam ghi địa chỉ ở phường Quy Nhơn. Chưa tìm được danh sách TTPVHCC 77 xã thuộc Gia Lai cũ |
| TP Hồ Chí Minh | Trang `<phường>.hochiminhcity.gov.vn` | 0 | Không phân giải được tên miền hoặc lỗi 503 (25/12/2026) |
| TP Hồ Chí Minh | Địa điểm 38 tổ địa bàn tại TTPVHCC cấp xã (ảnh trong bài Tuổi Trẻ 24/7/2025) | 37 TTPVHCC | Vũng Tàu ghi "Phường 1"; 130 phường, xã còn lại chưa có danh sách theo địa giới mới |
| TP Hồ Chí Minh | Báo Thanh Niên: bài 12 phường Thủ Đức (6/7/2025) và bài từng phường, xã (1/7–14/8/2025) | 17 UBND, 6 TTPVHCC | Bài đăng trước 1/7/2025 (Gia Định, Bảy Hiền, Chợ Lớn, Bến Thành, Chợ Quán, Sài Gòn, Quận 1 công bố 4 phường) còn ghi phường số, quận cũ |
| TP Hồ Chí Minh | Tuổi Trẻ "Địa chỉ trụ sở 168 phường, xã, đặc khu" (30/6/2025); PLO "Địa chỉ 168 trụ sở UBND và TTHCC cấp xã" (3/7/2025) | 0 | Cột trụ sở ghi "theo địa chỉ cũ" (phường cũ, TP Thủ Đức, huyện, tỉnh Bình Dương cũ) |
| TP Hồ Chí Minh (nạp 25/12/2026) | Lao Động 4–9/7/2025: trụ sở làm việc các xã, phường ở Xuyên Mộc, Châu Đức, Phú Mỹ, Bà Rịa cũ (đọc bằng trình duyệt) | 18 xã, phường: 17 UBND, 13 TTPVHCC | Tin báo, không dẫn số văn bản. Phần tả trụ sở cũ trong ngoặc chép vào ghi chú. Bỏ TTPVHCC Phú Mỹ ("phường Vạn Hạnh", tên cũ). Hồ Tràm, Ngãi Giao, Bà Rịa (TTPVHCC), Tân Phước (UBND) giữ nguồn đã có. Không chép công an xã (đã đủ 168). Bài Vũng Tàu đăng trước 1/7/2025, chưa đọc |
| Vĩnh Long (nạp 25/12/2026) | Lao Động "Danh sách địa chỉ, số điện thoại trực ban Công an 124 xã, phường tỉnh Vĩnh Long" (8/7/2025, bảng trong 7 ảnh) | 124 công an xã | Nguồn viết "Áp" ở nhiều dòng: chép thành "Ấp", ghi chú từng dòng. Bỏ nhãn "Trụ sở chính:" ra ghi chú. Tập Sơn ghi địa chỉ ở xã Trà Cú; Ngũ Lạc ghi số trực ban 12 chữ số, không chép |
| Bắc Ninh (TTPVHCC xã) | Chuyên trang "99 xã, phường tỉnh Bắc Ninh" (`baobacninhtv.vn/bando`, 29/9/2025) | 0 | Bài giới thiệu ghi dữ liệu do AI tổng hợp từ nhiều nguồn, kể cả nguồn trả phí; không phải bản chép văn bản nhà nước |
| Ninh Bình (TTPVHCC xã) | Trang `<xã>.ninhbinh.gov.vn` (đoán tên miền theo tên xã, 123/129 trang mở được, 25/12/2026) | 0 | Chỉ Khánh Thiện có khối "Trung tâm Phục vụ hành chính công - <địa chỉ>"; các trang khác chỉ ghi liên hệ UBND. Bài Công an tỉnh "Địa chỉ trụ sở của 129 Công an cấp xã" trên ninhbinh.gov.vn và congan.ninhbinh.gov.vn không kèm danh sách |
| Hà Tĩnh, Gia Lai (TTPVHCC xã) | Trang xã `thachkhe.hatinh.gov.vn`; trang TTPVHCC xã Gia Lai (Hra, Ia Tơr, An Hòa) | 0 | Cổng Hà Tĩnh vẫn báo "Hệ thống tạm thời gián đoạn" (25/12/2026). Trang xã Gia Lai chỉ ghi địa chỉ UBND hoặc tên, số di động lãnh đạo Trung tâm |
| Sơn La, Thanh Hóa (UBND xã) | Lao Động "Danh sách tên gọi, trụ sở làm việc các xã, phường mới ở Sơn La" (1/7/2025); Tuổi Trẻ "Tên gọi, địa chỉ trụ sở mới của 166 xã, phường tỉnh Thanh Hóa" (25/6/2025) | 0 | Chỉ tả trụ sở theo tòa nhà cũ ("Trụ sở đặt tại xã X cũ") |
| Thuế cơ sở (Nghệ An, Lâm Đồng, Hải Phòng, TP.HCM) | Tìm bài đăng địa chỉ Thuế cơ sở (25/12/2026) | 0 | Chỉ thấy trên thuvienphapluat.vn; chưa thấy bài của Thuế tỉnh hay báo ngành. Hải Phòng có Thông báo 01/TB-HPH, chưa tìm được bản gốc |
| TTPVHCC tỉnh Lâm Đồng, Đắk Lắk | Thông báo 08/UBND-HCC ngày 2/7/2025 (Lâm Đồng); Quyết định 0486/QĐ-UBND ngày 17/7/2025 (Đắk Lắk) | 0 | Chưa tìm được toàn văn; trang tóm tắt chỉ ghi cơ sở 2 Đắk Lắk (206 Trần Hưng Đạo, phường Tuy Hòa) đã ngừng hoạt động |
| Công an xã: Lâm Đồng, An Giang, Gia Lai, Đà Nẵng, Quảng Ngãi, Phú Thọ | Tìm danh sách trên báo (Lao Động, Tuổi Trẻ, Thanh Niên, VietNamNet, PLO) (25/12/2026) | 0 | Chỉ thấy danh bạ cũ trên trang công ty luật hoặc bài nêu số trưởng công an, không có địa chỉ |
| Tây Ninh (nạp 25/12/2026) | Báo Công Thương "Chi tiết địa chỉ và trụ sở làm việc của 96 xã, phường tỉnh Tây Ninh" (8/8/2025) | 19 UBND xã mới | Tin báo, không dẫn số văn bản. 7 dòng ghi xã, phường, thị trấn cũ (Tuyên Bình, Hòa Thành, Gò Dầu, Gia Lộc, Phước Chỉ, Phước Thạnh, Truông Mít) bị bỏ; 70 dòng lệch với trang xã đã có, giữ trang xã. Mỹ Quý ghi trùng địa chỉ "Ấp 2 xã Đức Huệ", không chép. Bài viết "Phước Chí", "UBND xã Kiến Tường" (nay là phường) |
| TP Hồ Chí Minh (TTPVHCC xã) | Thông báo 243/TB-UBND ngày 25/6/2025, Phụ lục II (168 trung tâm) | 0 | Thân văn bản có trên `sdttg.hochiminhcity.gov.vn`. Phụ lục II chỉ thấy trên `svhtt.hochiminhcity.gov.vn` (không phản hồi từ máy làm việc, có thể cần mạng Việt Nam), `donre.hochiminhcity.gov.vn` (tên miền không còn) và CDN của thuvienphapluat (trang tổng hợp, không dùng). Bài Báo Công Thương 26/6/2025 đính kèm phụ lục nhưng tệp đã bị gỡ. Cần người có mạng Việt Nam tải bản trên `svhtt` |
| Quảng Trị (công an xã) | Báo Quảng Trị "Thông báo địa chỉ trụ sở, thông tin liên hệ của Công an cấp xã tỉnh Quảng Trị" (78 đơn vị) | 0 | Trang báo trả 404, không có bản lưu trên Internet Archive; tìm trên `congan.quangtri.gov.vn` không thấy. Thông báo 20 điểm thu nhận căn cước (4/7/2025) không ghi tên đơn vị công an, không gán được cho xã |
| Lào Cai (công an xã, Yên Bái cũ) | Lao Động "Danh sách trụ sở làm việc của công an 51 xã, phường tại Yên Bái sau sắp xếp" (29/6/2025, thông báo của Văn phòng UBND tỉnh, 3 ảnh) | 0 | Chỉ ghi "Sử dụng trụ sở Công an xã X (trước hợp nhất)" |
| Cần Thơ (TTPVHCC xã) | Thông báo 77/TB-UBND (đã nạp 69 xã) | – | Rà lại 25/12/2026: các dòng còn lại chỉ ghi tên khu vực, ấp không có chữ "ấp"/"khu vực" hoặc chỉ ghi đường |
| Nghệ An (công an xã) | Phần mềm "Bản đồ số địa chỉ Công an cấp xã" của Công an tỉnh (tin Tiền Phong 19/8/2025) | 0 | Là bản đồ, không chép; bài báo không kèm danh sách |
| Công an xã: Đà Nẵng, Quảng Ngãi, Gia Lai (rà 25/12/2026) | Báo tỉnh, trang công an tỉnh | 0 | Chỉ thấy danh bạ theo huyện cũ trên trang công ty luật; chưa thấy danh sách công an cấp xã sau sắp xếp |
| TTPVHCC xã: Hà Tĩnh, Bắc Ninh (rà 25/12/2026) | Báo tỉnh, cổng tỉnh | 0 | Chỉ có tin chung (Bắc Ninh lập đường dây nóng tới 99 xã) và địa chỉ trung tâm cấp tỉnh cũ; không có danh sách xã |
| Trang xã còn thiếu UBND ở 13 tỉnh (quét lại 25/12/2026: Cao Bằng, Phú Thọ, Bắc Ninh, Khánh Hòa, Đồng Tháp, Ninh Bình, Hưng Yên, Quảng Trị, Quảng Ngãi, Thái Nguyên, Tuyên Quang, Hải Phòng, Nghệ An) | Trang chủ `<xã>.<tỉnh>.gov.vn` của 651 xã (568 trang mở được; Cao Bằng, Phú Thọ, Bắc Ninh, Khánh Hòa, Đồng Tháp không còn chặn) | 3 UBND (Xuân Trường, Tân Hòa, Tây Nha Trang) | Phần lớn chân trang chỉ ghi "Xã X, thành phố Hải Phòng", "Xã X, tỉnh Phú Thọ" hoặc để giá trị mẫu "......". Bắc Ninh còn ghi "thành phố Bắc Ninh". 5 trang xã Khánh Hòa (Đại Lãnh, Vạn Hưng, Tây Khánh Sơn, Bác Ái Đông, Phước Hà) dùng chung địa chỉ mẫu "9/8 Hương Điền, phường Nam Nha Trang". Trà Lĩnh: địa chỉ thấy được là của trụ sở xã Quốc Toản cũ đem cho thuê. Tên miền trùng khi bỏ dấu (Sơn Hạ/Sơn Hà, Mỹ Thọ/Mỹ Tho), không dùng. Số điện thoại là di động hoặc "000000000", không chép. Ba dòng mới được ghi thẳng vào `data/offices`. Từ 26/12/2026 `scripts/importers/chan_trang.py` chỉ thêm dòng chưa có, không xóa hay ghi đè dòng đã có |
| Trang giới thiệu, liên hệ, danh bạ của xã còn thiếu UBND (đọc 26/12/2026, 1.493 trang của 13 tỉnh) | `<xã>.<tỉnh>.gov.vn/gioi-thieu`, `/lien-he`, `/danh-ba`... | 6 UBND (Kim Điền, Tân Lập, Bến Hải, Mỹ Thủy, Bá Xuyên, Tam Tiến), TTPVHCC Tân Lập | Phần lớn trang chỉ ghi "đặt tại trụ sở xã X cũ" (Quang Long, Phú Thịnh, Trung Kênh, Tam Nông, Dân Chủ, Vinh Hưng, Cà Đam) hoặc chỉ tên xã (Hải Phòng). Bắc Ninh: Yên Định, Từ Sơn còn ghi "TP/thành phố Bắc Ninh"; Yên Phong ghi "xã" trong khi danh mục là phường; Nhã Nam hai trang ghi hai thôn khác nhau (Bãi Ban, Tứ Giáp); Cam Hiệp (Khánh Hòa) ghi địa chỉ ở xã Cam Lâm, chưa rõ. Trang xã Phú Thọ: 150/150 trang lần này không phản hồi |
| Trang xã Phú Thọ còn thiếu UBND (tải lại 25/12/2026 UTC, 150 trang; 69 mở được, 38 có trang chủ đọc được) | Chân trang `<xã>.phutho.gov.vn` | 11 UBND (Tân Lạc, Vân Sơn, Mường Bi, Tây Cốc, Vĩnh Chân, Yên Lập, Xuân Viên, Lập Thạch, Thái Hòa, Tam Sơn, Sông Lô) | Phần lớn chân trang còn để mẫu "..........., tỉnh Phú Thọ" hoặc chỉ tên xã. Vạn Xuân ghi "Khu 13 (Lam Sơn cũ)": nạp ngày 25/12 từ trang giới thiệu (xem dòng dưới). An Nghĩa: chân trang ghi thôn Phú Bình, xã An Nghĩa nhưng tiêu đề trang là "UBND xã Phú Nghĩa", chưa nạp. Số điện thoại là di động hoặc để chấm, không chép. 81 trang vẫn không phản hồi |
| Trang giới thiệu, liên hệ của xã Phú Thọ còn thiếu UBND (25/12/2026 UTC, 112 trang của 38 xã; 44 trang lỗi 500/504) | `<xã>.phutho.gov.vn/index.php/gioi-thieu...` | UBND Vân Bán, Hội Thịnh, Vạn Xuân; Công an xã Vân Bán | Vạn Xuân: trang giới thiệu ghi HĐND, UBND xã đặt tại "Khu 13 (Lam Sơn cũ)"; nạp "Khu 13, xã Vạn Xuân", phần trong ngoặc ghi vào notes. Hải Lựu ghi hai cơ sở (thôn Dân Chủ, thôn Hòa Bình), chưa rõ trụ sở UBND ở đâu, không nạp. Tam Dương chỉ ghi trụ sở UBND huyện cũ. 37 trang chủ thử lại lần ba vẫn lỗi 504 hoặc lỗi cơ sở dữ liệu |
| Quảng Ngãi (UBND xã) | Báo SGGP "Chi tiết 96 xã, phường, đặc khu của tỉnh Quảng Ngãi từ 1-7-2025" (bảng có cột Trụ sở) | 0 | Cột trụ sở chỉ ghi tòa nhà cũ ("UBND xã Nghĩa Dũng", "Huyện ủy Tư Nghĩa (cũ)", "Trung tâm hành chính huyện Bình Sơn (cũ)"); bảng có tên lãnh đạo, không chép (25/12/2026) |
| Quảng Ngãi (công an) | Thông báo kết luận của PCT UBND tỉnh về trụ sở Công an tỉnh (vanban.quangngai.gov.vn, 29/4/2026) | 0 | Nói về địa điểm xây trụ sở mới Công an tỉnh và PC07, không có địa chỉ công an xã |
| Khánh Hòa (TTPVHCC xã) | Phụ lục Thông báo 259/TB-UBND năm 2025 (65 trụ sở) | 0 | Chỉ thấy nhắc trên thuvienphapluat.vn; chưa tìm được bản trên trang của tỉnh. Phụ lục TB 253/TB-UBND cùng đợt chỉ ghi trụ sở cũ |
| An Giang (TTPVHCC xã) | Văn bản `sdttg.angiang.gov.vn/.../17040-vp-hcc.pdf` (8/2026) | 0 | Là công văn về bộ khẩu hiệu dịch vụ công, không có địa chỉ |
| Hưng Yên (TTPVHCC xã) | `hanhchinhcong.hungyen.gov.vn` | 0 | Chỉ có trang giới thiệu Trung tâm tỉnh; không có danh sách trung tâm cấp xã |
| Công an xã: Điện Biên, Cao Bằng, Thái Nguyên (25/12/2026) | Tìm thông báo trên báo, cổng công an tỉnh | 0 | Chỉ thấy danh bạ cũ trên trang công ty luật; `congan.thainguyen.gov.vn` chỉ ghi địa chỉ Công an tỉnh (238/1 đường Bắc Kạn, phường Phan Đình Phùng, đã có) |
| TP Hồ Chí Minh: trang phường, xã còn thiếu UBND (26/12/2026 UTC) | Thử `<tên>.hochiminhcity.gov.vn`, `phuong<tên>.gov.vn`, `xa<tên>.gov.vn` cho 123 phường, xã | UBND, TTPVHCC Cầu Kiệu (trang "Trụ sở cơ quan" `/offices`); UBND Tân Tạo | Chỉ 9 tên miền trả lời. Thới An: chân trang ghi địa chỉ công ty làm web (39 Lê Duẩn, Quận 1), không dùng. Thuận An, Bình Hưng Hòa, Tân Hưng, Đông Thạnh: trang không ghi địa chỉ trụ sở. Số máy bàn chép bỏ dấu ngoặc mã vùng, số gốc ghi ở notes |
| Nghệ An: trang "Danh bạ điện thoại" của 130 xã, phường (`<xã>.nghean.gov.vn/danh-ba-dien-thoai`, 26/12/2026 UTC) | Danh bạ theo cơ quan, kèm 21 trang con | UBND Cam Phục, Tiên Đồng | Chỉ 25 trang ghi địa chỉ, phần lớn là địa chỉ chân trang đã có. Trang con chỉ có tên, số di động cán bộ (không chép), không ghi địa chỉ. Mường Quàng ghi địa chỉ TTPVHCC, đã có |
| TP Hồ Chí Minh: thử `<tên>.tphcm.gov.vn` (theo đuôi thư `tantao@tphcm.gov.vn`) | Tên miền phường | 0 | Không phân giải được tên miền nào; chưa tìm được danh sách trang của 168 phường, xã |
| Hải Phòng (UBND xã) | Tạp chí VnBusiness 2/7/2025, bảng "Trụ sở làm việc của UBND từ ngày 1/7" của 114 xã, phường, đặc khu | 10 UBND (Hồng Bàng, Lê Chân, Nam Đồ Sơn, Hưng Đạo, Kiến Thụy, Kiến Hải, Kiến Hưng, Nghi Dương, Quyết Thắng, Hùng Thắng) | Phần lớn dòng chỉ tả tòa nhà cũ ("Trụ sở cũ của Đảng ủy, HĐND, UBND X"), không nạp. Bỏ An Lão (thị trấn An Lão), An Hưng (huyện An Lão), An Quang, An Trường, An Khánh, Tiên Minh (còn tên xã cũ), Cát Hải (thị trấn Cát Bà). Các phường có số nhà khác đều đã có, trùng với nguồn TTPVHCC của thành phố. Hồng Bàng: bài ghi bộ phận một cửa ở 203 Bạch Đằng, khác TTPVHCC đã có (số 6 Hồng Bàng) |
| Trang `/danh-ba-dien-thoai` của 438 xã còn thiếu UBND ở 11 tỉnh (trừ Nghệ An, Phú Thọ; 26/12/2026 UTC) | Danh bạ điện thoại trên trang xã | 0 | 224 trang trả về, chỉ 10 trang là danh bạ; không trang nào ghi địa chỉ trụ sở. Còn lại 404 hoặc lỗi |
| Trang chủ, `/gioi-thieu`, `/lien-he`, `/danh-ba-dien-thoai` của 327 xã còn thiếu UBND ở Tuyên Quang, Thanh Hóa, Đắk Lắk, Lâm Đồng, Đồng Nai, An Giang (26/12/2026 UTC) | Trang xã | 1 UBND (Xuân Bình, Thanh Hóa) | Trang Lâm Đồng phần lớn không kết nối được. Quảng Lập ghi "Thôn Pró Ngó - Tỉnh Lâm Đồng", không ghi tên xã nên script bỏ. Ea Kao (Đắk Lắk), Bắc Gia Nghĩa (Lâm Đồng) còn địa chỉ thành phố, phường cũ. `dongtien.thanhhoa.gov.vn` là trang phường Đông Tiến cũ, không phải xã Đồng Tiến |
| Cần Thơ (Công an xã) | Báo Lao Động 3/7/2025 "Danh sách trụ sở 103 Công an xã, phường" (theo Công an thành phố) | 89 công an xã, phường | Chưa thấy bản trên trang Công an thành phố. Bài thiếu mục 9-16 (8 phường). Bỏ Long Phú 1 (ghi phường Trà Lồng cũ), Hiệp Hưng (ghi thị trấn Cây Dương), Châu Thành (script bỏ vì "ấp Thị Trấn"). Thới Lai, Phú Hữu, Vị Thủy đã có từ nguồn căn cước |
| Phú Thọ (Công an xã) | Tuổi Trẻ 6/7/2025 "Địa chỉ tiếp nhận hồ sơ, cấp đổi giấy phép lái xe của Công an tỉnh Phú Thọ" (theo Phòng CSGT) | 19 công an xã, phường | Bảng chỉ có 20 công an xã, phường; phường Hòa Bình chỉ ghi tên phường. Chưa thấy danh sách trụ sở của 128 công an xã còn lại |
| Công an xã: Cần Thơ (mục 9-16), Gia Lai, Lâm Đồng, Đà Nẵng, Quảng Ngãi, Lào Cai, Thái Nguyên (26/12/2026 UTC) | Tìm danh sách trụ sở, điểm căn cước, điểm đổi giấy phép lái xe | 0 | Chỉ thấy trang tổng hợp (thuviennhadat, luatduonggia, congtyluatacc); Lâm Đồng có tin "41 địa điểm thu nhận hồ sơ" nhưng không kèm danh sách |
| Tuyên Quang (TTPVHCC xã) | Thông báo 08/TB-UBND ngày 10/7/2025 của UBND tỉnh: địa điểm Trung tâm Phục vụ hành chính công cấp tỉnh, cấp xã (nạp 26/12/2026 UTC) | 124 xã, phường + cơ sở 2 cấp tỉnh | Bản gốc là tệp đính kèm bài đăng 10/7/2025 trên `tuyenquang.gov.vn` (kho `khodulieu.sohoa.tuyenquang.gov.vn`; curl bị tường lửa chặn, phải gửi kèm Referer của trang). Văn bản thay thế Thông báo 78/TB-UBND. Hai dòng lệch với Thông báo 78 nên giữ dòng cũ: Minh Xuân (văn bản 08 ghi "Trường Chính", văn bản 78 ghi "Trường Chinh") và Trung Sơn (chỉ khác đuôi "tỉnh Tuyên Quang") |
| TTPVHCC xã: An Giang, Gia Lai (26/12/2026 UTC) | Tìm danh sách trên báo, trang tỉnh | 0 | An Giang: bài Đại biểu Nhân dân "Chi tiết địa chỉ 102 xã, phường và 3 đặc khu" giống bài Công Thương đã xem, chỉ tả trụ sở theo tòa nhà cũ. Gia Lai: chỉ thấy trang tổng hợp |
| Thuế cơ sở: Hưng Yên, Thái Nguyên, Hà Tĩnh (26/12/2026 UTC) | Tìm bài của Thuế tỉnh, báo về Quyết định 1378/QĐ-CT | 0 | Chỉ thấy trên thuvienphapluat.vn. Hà Tĩnh có Thông báo 02/TB-HTI (con dấu, địa chỉ Thuế tỉnh và đơn vị trực thuộc), chưa tìm được bản gốc |
| TP Hồ Chí Minh (TTPVHCC xã, rà lại 26/12/2026 UTC) | Phụ lục II Thông báo 243/TB-UBND: Công báo `congbao.hochiminhcity.gov.vn`; bài Thanh Tra 26/6/2025 "TP HCM công khai thông tin của Bộ phận 1 cửa cấp tỉnh, cấp xã mới" | 0 | Công báo chỉ đăng quyết định, chỉ thị, kế hoạch...; không có mục thông báo. Bài Thanh Tra chỉ nói có danh sách 168 trụ sở, không đăng bảng. Bản trích trên thuvienphapluat.vn không dùng |
| Đọc lại bằng Chrome trên máy (26/12/2026 UTC) | Các trang trước không tải được bằng công cụ tải | 0 | Phụ lục II TB 243 trên `svhtt.hochiminhcity.gov.vn`: Chrome cũng báo lỗi kết nối (cùng mạng, vẫn cần mạng Việt Nam). Trang xã Lâm Đồng mở được nhưng chân trang chỉ ghi "Tỉnh Lâm Đồng", trang giới thiệu, liên hệ, danh bạ của 10 xã đọc thử không có địa chỉ trụ sở (`luongson.lamdong.gov.vn` không có tên miền). `congan.angiang.gov.vn/cong-an-cap-xa` đòi đăng nhập. Bài Báo Quảng Trị về Công an cấp xã vẫn 404; chỉ thấy bản đăng lại trên Facebook, không dùng. Trang xã Hà Tĩnh mở được; Đức Quang, Trường Lưu để địa chỉ mẫu của UBND tỉnh ("Số 19 đường Nguyễn Tất Thành", thư ubhatinh@), không nạp |
| TP Hồ Chí Minh: bài Lao Động về trụ sở phường, xã mới (đọc bằng Chrome trên máy, 26/12/2026 UTC) | "Chi tiết trụ sở làm việc của các phường ở Vũng Tàu" (28/6/2025), "...các xã ở huyện Long Đất cũ" (7/7/2025), "Các trụ sở phường mới ở TPHCM đồng loạt chỉnh trang" (27/6/2025) | 10 UBND, 8 TTPVHCC (Vũng Tàu, Tam Thắng, Rạch Dừa, Phước Thắng, Long Điền, Đất Đỏ, Long Hải, Chợ Lớn, An Đông, Chợ Quán, Tân Bình) | Long Sơn không ghi địa chỉ. TTPVHCC Đất Đỏ, An Đông giữ dòng đã có. Bài "Trụ sở UBND Quận 11 trở thành trụ sở của phường Bình Thới mới" (14/6/2025) đăng trước khi trụ sở được chốt (Bình Thới, Hòa Bình, Minh Phụng, Phú Thọ), không nạp. Bài trụ sở phường Bình Dương (30/6/2025) trùng dòng đã có. Các bài Lao Động khác cho khu Bình Dương cũ chưa ghi trụ sở từng phường, xã |
| TP Hồ Chí Minh, khu Bình Dương cũ (đọc bằng Chrome, 26/12/2026 UTC) | Tuổi Trẻ "Địa chỉ trụ sở trung tâm hành chính 36 xã, phường mới ở Bình Dương" (15/6/2025); VietNamNet "Loạt trụ sở phường ở Bình Dương thay biển tên, địa chỉ thuộc TPHCM" (29/6/2025) | 1 UBND (Thuận An, VietNamNet) | Bảng Tuổi Trẻ ghi địa chỉ theo địa giới cũ ("Thủ Dầu Một, Bình Dương", "Thuận An, Bình Dương"). VietNamNet: Lái Thiêu chỉ ghi tên đường, Thủ Dầu Một ghi "đường Quang Trung, phường Phú Cường" (phường cũ) |
| Trang xã Phú Thọ còn thiếu UBND (đọc bằng Chrome, 26/12/2026 UTC) | `<xã>.phutho.gov.vn` (Thống Nhất, Đà Bắc, Yên Phú) | 0 | Chrome mở được, nhưng chân trang ghi địa chỉ cũ ("Thành phố Hòa Bình, Tỉnh Hòa Bình", "huyện Lạc Sơn, Tỉnh Hòa Bình") hoặc "Xã X, tỉnh Phú Thọ" với số điện thoại để trống |
| Khánh Hòa (TTPVHCC, UBND xã; nạp 26/12/2026 UTC) | Thông báo 259/TB-UBND ngày 27/6/2025, bản ký số trên `snnmt.khanhhoa.gov.vn/Portals/0/259_signed_1.pdf` (phụ lục ảnh quét, đọc bằng Chrome) | 34 TTPVHCC, 6 UBND | Mỗi ô ghi "Trụ sở ... cũ (địa chỉ)"; chỉ chép địa chỉ trong ngoặc. Bỏ 26 xã, phường, đặc khu: Cam Ranh, Bắc Cam Ranh, Cam Lâm và phần lớn khu vực Ninh Thuận cũ (địa chỉ còn phường, xã, thị trấn cũ), Suối Dầu, Cam Hiệp, Cam An, Ninh Chử, Thuận Nam, Phước Hữu, Phước Hậu, Cà Ná, Phước Dinh, Ninh Hải, Xuân Hải, Mỹ Sơn, Bác Ái Tây, Trường Sa (chỉ tả tòa nhà cũ). UBND đã có từ trang xã được giữ nguyên; một số lệch với văn bản (Tây Nha Trang, Ba Ngòi, Diên Lâm, Khánh Vĩnh, Tây Khánh Vĩnh, Bác Ái) |
| An Giang (UBND, TTPVHCC, công an xã thuộc An Giang cũ; nạp 26/12/2026 UTC) | Công văn 2002/SNV-CCHC&XDCQ ngày 17/6/2025 của Sở Nội vụ, bảng 4 ảnh trên `angiang.gov.vn` (bài 20/6/2025) | 20 TTPVHCC, 16 công an, 15 UBND | Chép tay từ ảnh, 54 xã, phường. Phần lớn ô ghi địa chỉ theo thị trấn, thị xã hoặc xã, phường cũ nên không nạp. Bộ lọc tên cũ không bắt được "phường Châu Phú B", "phường Long Thạnh", "xã Long Điền A", nên importer có thêm tùy chọn `own_unit_only`: chỉ nhận địa chỉ ghi đúng tên xã, phường của dòng. Ô công an có nhiều trụ sở mà không ghi trụ sở chính thì để trống. Chưa có bảng tương tự cho 48 xã, phường, đặc khu thuộc Kiên Giang cũ |
| Ninh Bình (TTPVHCC tỉnh; nạp 26/12/2026 UTC) | Thông báo 156/TB-UBND ngày 22/10/2026, PDF trên `ninhbinh.gov.vn` | 1 | Từ 1/11/2026 Trung tâm tỉnh chỉ tiếp nhận ở trụ sở chính (đường Nguyễn Bặc, phường Hoa Lư). Danh sách Trung tâm cấp xã Ninh Bình, Hà Tĩnh chưa tìm được trên cổng tỉnh (chỉ có trang từng xã; bài `hatinh.gov.vn` 8/7/2025 chỉ có số liệu hồ sơ) |

| Quảng Trị (công an xã, phường) | Thông báo 20 địa điểm thu nhận hồ sơ căn cước, `congan.quangtri.gov.vn` (4/7/2025) | 0 | Chỉ liệt kê 20 điểm thu nhận hồ sơ căn cước, không nói đó là trụ sở Công an xã, phường nên không nạp. Chưa tìm được danh sách trụ sở Công an 78 xã, phường trên cổng nhà nước. |
| Hưng Yên, Bắc Ninh, Cao Bằng, Điện Biên (TTPVHCC xã, phường) | Tìm trên `hungyen.gov.vn`, `bacninh.gov.vn`, `caobang.gov.vn` (26/12/2026) | 0 | Chỉ có trang giới thiệu từng xã (Hưng Yên) hoặc thông báo Trung tâm cấp tỉnh. Chưa thấy danh sách toàn tỉnh. |
| Gia Lai (TTPVHCC xã thuộc Gia Lai cũ, 76 xã, phường; rà 26/12/2026 UTC) | Tìm trên `gialai.gov.vn` và trang từng xã | 0 | Thông báo 264/TB-UBND chỉ cho 58 xã, phường thuộc Bình Định cũ (đã nạp). Phần Gia Lai cũ chưa thấy văn bản tổng hợp; trang xã chỉ ghi địa chỉ UBND hoặc số di động lãnh đạo. |
| Đắk Lắk (TTPVHCC; 26/12/2026 UTC) | UBND TP Buôn Ma Thuột "thông báo địa chỉ hoạt động" 27/6/2025, `daklak.gov.vn` | 0 | Chỉ 6 phường, xã. Toàn bộ địa chỉ tả theo trụ sở cũ ("địa chỉ cũ: 27 Trường Chinh – phường Tân Lợi") nên không nạp. Chưa thấy danh sách toàn tỉnh. |
