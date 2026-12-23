# Nguồn đã biết, chưa chép

Đầu mối cho người đóng góp. Chép xong một nguồn thì khai trong `data/sources.csv` và xoá dòng ở đây.
Chỉ nhận địa chỉ theo địa giới sau 1/7/2025 (xem [CONTRIBUTING.md](../CONTRIBUTING.md#quy-tắc)).

## Đầu mối cụ thể

| Tỉnh | Văn bản | Nội dung | Ghi chú |
|---|---|---|---|
| Cả nước | Nghị quyết điều chỉnh địa giới sau 1/7/2025 chưa có trong `data/units/changes.csv` | Thay đổi tỉnh, xã | Đã ghi 4 nghị quyết năm 2026 |
| Hà Nội | Thông báo 729/TB-UBND ngày 25/6/2025 | Trụ sở UBND 126 xã, phường | Còn thiếu STT 86–126 |
| Thanh Hóa | Công văn 1179/VP-HCKSTTHC ngày 24/6/2025 của Văn phòng UBND tỉnh | Địa chỉ, đường dây nóng trung tâm phục vụ hành chính công 166 xã | Trang `thanhhoa.gov.vn/portal/Pages/2025-6-25/Cong-khai-dia-chi-duong-day-nong-cua-Trung-tam-Phuve9abt.aspx` đã gỡ (404); Internet Archive có bản lưu ngày 15/12/2025 |
| Hà Tĩnh | Thông báo 354/TB-UBND năm 2025, phụ lục | Trụ sở Đảng ủy, UBND 69 xã, phường | Cổng hatinh.gov.vn báo "tạm thời gián đoạn" (12/2026); chỉ thấy bản chép trên trang luật, không dùng được |
| Cao Bằng | Công văn 1826/UBND-KT ngày 20/6/2025 (Báo Cao Bằng đưa tin) | Trụ sở làm việc các xã, phường mới | Cần xem địa chỉ có theo địa giới mới không |
| Tuyên Quang | Văn bản của tỉnh về các xã thuộc tỉnh Hà Giang cũ | Trung tâm phục vụ hành chính công | Thông báo 78/TB-UBND chỉ có 51 xã của Tuyên Quang cũ |
| Cả nước | Cổng TTĐT Chính phủ, trang Thông tin tỉnh thành (`chinhphu.vn/thong-tin-tinh-thanh?city=<mã>`) | Trụ sở UBND tỉnh | Đã chép 29/34 tỉnh. Chưa đạt: Hà Nội ("Hoàn Kiếm", không ghi phường), Cao Bằng và Quảng Ninh (còn "thành phố Cao Bằng", "Thành phố Hạ Long"), Lâm Đồng ("phường Xuân Hương, Đà Lạt"), Đồng Nai (ghi "Trần Biên", danh mục là "Trấn Biên") |
| Nhiều tỉnh | Trang `congan.<tỉnh>.gov.vn` | Trụ sở Công an tỉnh | Chưa có: Hà Nội, Huế, Đà Nẵng, Gia Lai, Đồng Tháp (chân trang không ghi hoặc trang lỗi); Phú Thọ (chỉ có địa chỉ Phòng Tham mưu); Nghệ An, Quảng Trị (không ghi phường); Khánh Hòa đã chép từ thông báo đấu giá trên cổng Công an tỉnh; TP Hồ Chí Minh (còn ghi quận) |
| Nhiều tỉnh | Trang thông tin điện tử của từng xã (`<xã>.<tỉnh>.gov.vn`) | Trụ sở UBND xã | Đã chép 1.707 xã có địa chỉ đủ chi tiết, từ chân trang hoặc trang giới thiệu, liên hệ; bỏ các trang chỉ ghi tên xã (Quảng Ninh qua `quangninh.gov.vn/donvi/<xã>`). Còn ít hoặc chưa có: Thái Nguyên 0/92 (trang xã không ghi trụ sở), Quảng Ninh 33/54, TP Hồ Chí Minh 2/168 (không tìm thấy trang xã theo tên); An Giang 2/102, Gia Lai 16/135, Phú Thọ 18/148, Điện Biên 10/45 (trang xã chỉ ghi tên xã hoặc địa giới cũ); Tuyên Quang 44/124 |
| Ninh Bình, Nghệ An, Gia Lai, Hải Phòng, Phú Thọ và các tỉnh còn trống | Thông báo địa chỉ trụ sở Công an cấp xã | Trụ sở Công an xã | Báo có tin Công an Ninh Bình công bố 129 trụ sở nhưng cổng `congan.ninhbinh.gov.vn` không đăng danh sách; các tỉnh khác chưa thấy văn bản trên trang nhà nước. Danh sách trên trang công ty luật, trang tổng hợp không dùng |
| Hà Tĩnh | Nghị quyết HĐND từng xã về sắp xếp, đặt tên thôn, tổ dân phố | Tên 827 thôn, tổ dân phố | Số lượng đã nạp (`data/units/village-counts.csv`, theo QĐ 1508/QĐ-UBND). Tên chưa có: kho văn bản trên trang xã (`/vi/get-document-json`) chỉ có văn bản của UBND xã, chưa thấy nghị quyết HĐND. Đối chiếu 23/12/2026: trang giới thiệu Kỳ Xuân, Hương Bình, Trường Lưu, Phúc Trạch (12), Vũng Áng (9), Bắc Hồng Lĩnh (10) khớp số sau sắp xếp; Kim Hoa, Mai Phụ, Hương Xuân, Hương Phố, Vũ Quang, Hồng Lộc còn ghi số trước sắp xếp |
| Cả nước | Nghị quyết HĐND xã về sắp xếp, đặt tên thôn, tổ dân phố (từ 7/2026) | Danh sách thôn, tổ dân phố | Mỗi xã một văn bản, đăng trên trang riêng của xã; chưa có danh mục chung cấp quốc gia |
| Vĩnh Long | Phương án tổng thể sắp xếp ấp, khóm, khu phố 2026 (UBND tỉnh, Sở Nội vụ) | Tổng ấp, khóm, khu phố trước và sau sắp xếp | Chưa nạp: cổng tỉnh, Báo Vĩnh Long chỉ có số từng phường (Cái Vồn, Nguyệt Hóa, Duyên Hải) và QĐ 5678/QĐ-UBND (264 ấp, khóm vùng dân tộc thiểu số). Số 1.496 chỉ thấy trên trang bất động sản: không dùng (đọc 23/12/2026) |
| Lâm Đồng | Kết quả sắp xếp thôn, tổ dân phố sau 1/7/2026 | Tổng thôn, tổ dân phố sau cùng | Đã nạp số dự kiến 2.773 → 1.656 (Tờ trình 516/TTr-SNV, Báo Lâm Đồng 8/6/2026). Tỉnh ủy yêu cầu giảm tối thiểu 50%, Phương án 8760/PA-UBND ngày 9/6/2026 có thể khác; chưa tìm được tổng sau cùng |
| Hưng Yên, Điện Biên | Phương án, báo tỉnh | Tổng thôn, tổ dân phố trước sắp xếp | Bài đã nạp chỉ ghi số sau sắp xếp (Hưng Yên 1.322, Điện Biên 888) và mức giảm; `count_before` để trống, không tự cộng |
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
