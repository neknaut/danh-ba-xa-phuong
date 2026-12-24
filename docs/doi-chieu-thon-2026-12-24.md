# Kết quả đối chiếu tên thôn ngày 24/12/2026

Sau ba đợt, [danh mục](../data/units/villages.csv) có **47.983 dòng**. Trong đó 18.203 dòng có nguồn ngoài bảng tổng hợp, 29.780 dòng ở 31 tỉnh, thành còn chờ đối chiếu. Tra `source_id` trong [danh mục nguồn](../data/sources.csv) để xem loại nguồn, ngày, đường dẫn và phạm vi sử dụng. [Bảng theo tỉnh](../data/villages/audit.csv) tách số dòng còn chờ khỏi chênh lệch với tổng tham chiếu.

## Đợt 3 · Vĩnh Long

[Phụ lục Quyết định 4834/QĐ-UBND ngày 03/08/2026](https://cdn.thuvienphapluat.vn/uploads/laodongtienluong/20230301/NPKP/03082026/PL-QD-4834.pdf) của UBND tỉnh được đăng lại trên Thư Viện Pháp Luật. Có **1.496 dòng** thuộc 124 xã, phường. Đã thay nguồn cho **1.493 tên**, giữ nguyên các tên trong CSV và nâng số đơn vị có số lượng lên **842**. Đếm riêng các dòng địa bàn dưới từng tiêu đề, đối chiếu với số tổ của xã, phường và số tên trong CSV. Chưa gán trạng thái hoàn thành cấp tỉnh từ phụ lục về an ninh, trật tự.

Ba dòng còn chờ gồm ấp Phú Mỹ tại Châu Thành (29374), STT 34.15 ghi “Áp Phú Mỹ”, cùng ấp Long Hậu và ấp Bến Ngự tại Mỹ Long (29419). Trang 16 ghi hai dòng cuối dưới tiêu đề 46 với STT 47, trùng số của xã Vinh Kim ở trang 17. Giữ mã hiện có, chờ văn bản xác nhận của xã.

## Đợt 2 · 10 tỉnh, thành

Đợt này thay nguồn cho **11.415 dòng**, gồm 7.561 dòng từ văn bản trên cổng nhà nước, 5 từ bài của xã và 3.849 từ bản đăng lại một phụ lục của UBND TP.HCM. Không thêm hoặc xóa dòng tên. Bổ sung số lượng cho 283 đơn vị cấp xã, nâng tổng lên [718 đơn vị](../data/units/village-counts.csv).

| Tỉnh, thành | Thay nguồn | Còn tạm sau đợt 2 | Căn cứ và giới hạn |
|---|---:|---:|---|
| Tuyên Quang | 1.700 | 103 | [QĐ 2103/QĐ-UBND](https://sodantocvatongiao.tuyenquang.gov.vn/vi/tin-bai/bo-dan-toc-va-ton-giao-cong-bo-danh-sach-thon-vung-dtts-mien-nui-giai-doan-2026-2030?type=NEWS&id=259560), [phần 1](https://khodulieu.sohoa.tuyenquang.gov.vn/congthongtin/media/ba2627e01d31c31e8c2a47f626654ffc.pdf) và [phần 2](https://khodulieu.sohoa.tuyenquang.gov.vn/congthongtin/media/89943966d3bd5a024836cfd37f3be385.pdf). Có 1.730 dòng thuộc phạm vi chuyên đề. Giữ riêng các trường hợp khác tên, khác số hoặc thiếu thành phần tên. Mốc 1.890 là kế hoạch. |
| Hải Phòng | 1.723 | 0 | [QĐ 4337/QĐ-UBND](https://cdn.haiphong.gov.vn/gov-hpg/1/steeringdocument/2026/10/quyet-dinh-so-4337-so-luong-to-bao-ve-an-ninh-trat-tu-tren-dia-ban-thanh-pho639279964044306294.pdf), phụ lục II, 114 đơn vị cấp xã. Bỏ chữ g bị tách nhầm từ “Thông” trong ba tên ở bảng dưới. Mốc kế hoạch cấp thành phố được giữ riêng. |
| TP.HCM | 3.849 | 73 | [QĐ 5806/QĐ-UBND, phụ lục 2, bản đăng lại](https://dbnd.1cdn.vn/2026/09/16/chitiet-ap-thon-kdc.pdf). Có 3.923 dòng chi tiết, dòng tổng ghi 3.927 ở cột STT. Giữ mốc tham chiếu 3.925. Không tự thêm tên từ chênh lệch này. |
| Phú Thọ | 29 | 3.023 | [Thông báo 151/TB-UBND](https://vomieu.phutho.gov.vn/thong-tin-sat-nhap-khu-dan-cu/4f475396b2ae0c139c54f6cd7c7a240a-281523) xác nhận 29 thôn xã Võ Miếu. Ghi nguồn gốc của 16 thôn sắp xếp, 2 thôn đổi tên và đánh dấu 11 thôn giữ nguyên. |
| Hà Nội | 5 | 2.761 | Chỉ dùng các tên trong nội dung bài của xã [Hòa Xá ngày 03/08](https://hoaxa.hanoi.gov.vn/thong-tin-khoi-dang/khi-the-moi-tu-cac-buoi-sinh-hoat-chi-bo-sau-sap-nhap-thon-2716260805233417496.htm), [ngày 12/10](https://hoaxa.hanoi.gov.vn/chi-dao-dieu-hanh/hdnd-xa-hoa-xa-trien-khai-giam-sat-hoat-dong-cua-cac-thon-sau-sap-xep-2716261129164440475.htm) và [Hạ Bằng](https://habang.hanoi.gov.vn/chinh-tri-67873/ron-rang-ngay-hoi-dai-doan-ket-toan-dan-toc-va-ngay-van-hoa-viet-nam-tai-thon-ha-bang-1-2708261111091113358.htm). Liên kết Cao Bằng trong bảng cũ không chứng minh tên tại Hà Nội. |
| Thái Nguyên | 1.220 | 180 | [QĐ 2277/QĐ-UBND](https://pbgdplthainguyen.gov.vn/news/gioi-thieu-noi-dung-van-ban-phap-luat-moi/phe-duyet-danh-sach-thon-vung-dong-bao-dan-toc-thieu-so-va-mien-nui-thon-dac-biet-kho-khan-tren-dia-ban-tinh-thai-nguyen-1855.html). Phụ lục I có 1.048 dòng, phụ lục II có 179 dòng. Ưu tiên cột tên mới. Loại khỏi lượt xác nhận những tên lặp trong cùng xã, gồm Xóm 4, Xuân Quang và Phố Trào. |
| Sơn La | 1.353 | 41 | [QĐ 2072/QĐ-UBND](https://sonla.gov.vn/?pageid=27160&p_steering=114326), 1.394 dòng ở 75 xã, phường. Tiểu khu 19/5 xuất hiện hai lần trong cùng đơn vị 03985. |
| Điện Biên | 886 | 2 | [QĐ 1842/QĐ-UBND](https://qppl.dienbien.gov.vn/qlvb/vbpq.nsf/str/B74C2088525E48A647258E57000EA1CC/$file/Bieu-danh-sach-thon-kem-QD(17.08.2026_08h12p31)_signed.pdf), 888 dòng ở 45 xã, phường. Hai dòng ghi “Ban” tại Sín Thầu cần kiểm tra thêm. |
| Lai Châu | 611 | 5 | [QĐ 1752/QĐ-UBND](https://pbgdpl.laichau.gov.vn/tin-tuc-su-kien/lai-chau-ban-hanh-quyet-dinh-phe-duyet-danh-sach-thon-vung-dan-toc-thieu-so-va-mien-nui-thon-dac-biet-kho-khan-giai-doan-2026-2030-2288.html?download=1&id=1), 616 dòng ở 38 xã, phường. Xác định mã theo tên xã trong tỉnh. Ví dụ cần làm rõ ở Tả Lèng là Tả Cu Tỷ và Ngài Chù. |
| Quảng Trị | 39 | 877 | [QĐ 3972/QĐ-UBND](https://www1.quangtri.gov.vn/van-ban-moi?_PublicVBPQPortlet_WAR_3cmsnewportlet2_INSTANCE_iEEOeVo4vjM1_action=PublicVBPQController&idcqbanhanh=350012&idnoidung=1789986013393&p_p_id=PublicVBPQPortlet_WAR_3cmsnewportlet2_INSTANCE_iEEOeVo4vjM1&p_p_lifecycle=0&p_p_mode=view&p_p_state=normal&tw=0), tệp 3972_0001.pdf. Dùng các dòng ghi rõ loại và tên. Trang 24, STT 78 ghi Cồn Cỏ “Không tổ chức thôn, TDP”. Ghi 0 cho mã 19742. Con số 917 trong quyết định là số đội dân phòng. |

### Ba tên sửa tại Hải Phòng

| Mã xã | Phụ lục II | Tên cũ trong CSV | Tên sau khi tách loại |
|---|---|---|---|
| 11629 | Xã An Lão, STT 17, “Thông Bách Phương” | g Bách Phương | Bách Phương |
| 10843 | Xã Hà Nam, STT 4, “Thông Kim Can” | g Kim Can | Kim Can |
| 10843 | Xã Hà Nam, STT 9, “Thông Mạc Xá” | g Mạc Xá | Mạc Xá |

Các dòng trên đã có loại `thon`. Chữ g nằm ở cuối từ chỉ loại viết sai trong biểu, được bỏ khỏi trường tên. Giữ nguyên mã xã, loại và tên của các dòng khác.

### Cách kiểm tra và việc còn lại

Đối chiếu trong cùng tỉnh và cùng xã, theo loại và tên. Với bản quét, đọc từng ô, kiểm tra lại tiêu đề, số thứ tự và những chỗ nhận dạng sai trên ảnh. Chuẩn hóa khoảng trắng, Unicode, hoa thường, vị trí dấu thanh và các cách viết tắt như TDP, KP khi so. Không suy tên từ vị trí dòng. Nếu khóa đối chiếu trùng trong xã, giữ nguồn tạm. Các phụ lục chuyên đề chứng minh tên tại thời điểm ban hành. Khi có tranh chấp về đổi tên, ưu tiên nghị quyết đặt tên và văn bản đính chính.

- Tìm tổng sau sắp xếp của Vĩnh Long trước khi tính chênh lệch. Rà theo xã tại Lào Cai, Phú Thọ và Hà Nội, nơi số dòng lần lượt lệch −37, −19 và +11 so với mốc đã công bố. Chênh lệch chưa chỉ ra dòng phải thêm hay xóa.
- Kiểm tra thôn Quy Thiện giữa Triệu Phong và Vĩnh Định, Quảng Trị. Trang 24 đặt dòng này ở STT 12 của Triệu Phong, trong khi CSV ghi Vĩnh Định. Giữ nguyên mã và chưa ghi tổng hai xã khi chưa có quyết định sắp xếp hoặc văn bản xác nhận.
- Ở TP.HCM, rà lại khu phố Hòa Lân 1 và ấp Trung Nghĩa bị lặp trong phụ lục. Tại Tuyên Quang, tách các trường hợp khác cách đánh số ở Bình Thuận và Cán Tỷ khỏi các trường hợp khác hẳn tên.

## Đợt 1 · Kết quả trước khi đối chiếu thêm

Đã thay nguồn tạm cho 4.451 dòng, bổ sung 17 tên và sửa hai cách ghi. Tổng số tăng từ 47.966 lên 47.983. Có 42.688 dòng còn dùng bảng tổng hợp. Đối chiếu `source_id` của từng tên với [danh mục nguồn](../data/sources.csv). [Bảng theo tỉnh](../data/villages/audit.csv) phân biệt số dòng tạm với chênh lệch tổng.

## 17 tên bổ sung

| Mã xã | Xã | Tên và căn cứ |
|---|---|---|
| 30112 | Mỹ Hiệp, Đồng Tháp | [UBND xã liệt kê 15 ấp](https://myhiep.dongthap.gov.vn/gi%E1%BB%9Bi-thi%E1%BB%87u). Ngoài ấp 1 đến 4 đã có, bổ sung Bình Phú Lợi, Bình Hòa, Bình Linh, Bình Mỹ A, Bình Mỹ B, Bình Tân, Bình Hưng và Mỹ Long 1 đến 4. |
| 01327 | Cô Ba, Cao Bằng | [Thông báo 39/TB-UBND](https://coba.caobang.gov.vn/thoi-su/thong-bao-sap-xep-sap-nhap-xom-tren-dia-ban-xa-co-ba-1064147), mục 1–4, ghi xóm Khuổi Giào. Đối chiếu cả 15 xóm và ghi các xóm cũ hợp thành. |
| 01456 | Quang Hán, Cao Bằng | [Nghị quyết 16/NQ-HĐND](https://quanghan.caobang.gov.vn/hoat-dong-hdnd-ubnd/nghi-quyet-ve-viec-sap-xep-sap-nhap-dat-ten-cac-xom-tren-dia-ban-xa-quang-han-1063816), phụ lục trang 3–4, STT 14 ghi xóm Minh Khai. Xã còn 16 xóm. |
| 01774 | Tam Kim, Cao Bằng | [Trang thông tin xã Tam Kim](https://tamkim.caobang.gov.vn/trang-chu/xom-phai-khat-ngay-hoi-dai-doan-ket-toan-dan-toc-gan-voi-ngay-van-hoa-viet-nam-nam-2026-1083791) xác nhận xóm Phai Khắt. Còn 11 tên khác của xã cần đối chiếu. |
| 15229 | Thành Vinh, Thanh Hóa | [Thông tin công bố nghị quyết của xã](https://thanhvinh.thanhhoa.gov.vn/kinh-te-chinh-tri-132446/xa-thanh-vinh-to-chuc-le-cong-bo-nghi-quyet-quyet-dinh-ve-sap-xep-sap-nhap-thon-va-cong-tac-to-chuc-can-bo-767135) ghi thôn Thành Mỹ hợp thành từ Tây Hương, Lệ Cẩm 1 và Lệ Cẩm 2. Ghi lại nguồn gốc 10 thôn mới và 2 thôn giữ nguyên. |
| 15976 | Hoằng Châu, Thanh Hóa | [Danh mục của Sở Nội vụ](https://i.baothanhhoa.vn/news/2631/245d1162335t09395l1-thong-ke-thong7.docx) ghi Phượng Ngô ở STT 6, thiếu tiền tố. [Trang xã xác nhận 14/14 thôn](https://hoangchau.thanhhoa.gov.vn/mttq-va-cac-doan-the/hoang-chau-soi-noi-cac-hoat-dong-ngay-hoi-dai-doan-ket-toan-dan-toc-lan-toa-suc-manh-doan-ket-tu-moi-khu-dan-cu-840023). Hai nguồn kết hợp xác định tên và loại. |
| 23149 | Tánh Linh, Lâm Đồng | [Thông báo 2424/TB-UBND](https://tanhlinh.lamdong.gov.vn/thong-bao/thong-bao-ve-viec-cong-bo-so-lieu-so-ho-cua-cac-thon-tren-dia-ban-xa-tanh-linh-nam-2026-1103572) ngày 17/12, mục 1 ghi 12 thôn. Bổ sung Biển Lạc theo STT 1 và sửa Lạc thuận thành Lạc Thuận theo STT 7. |

## Cách đối chiếu các phụ lục

- **Thanh Hóa.** [Báo Thanh Hóa đăng lại danh mục theo Công văn 5487/SNV-XDCQ&CTTN](https://baothanhhoa.vn/danh-sach-ten-goi-thon-to-dan-pho-thuoc-cac-xa-phuong-tren-dia-ban-tinh-thanh-hoa-296782.htm) của Sở Nội vụ, số liệu ngày 20/07. So theo 166 xã, phường và 1.933 tên. Ở Thạch Quảng, phụ lục viết “Thông Quảng Phong”. [Quyết định 1717/QĐ-UBND](https://qppl.thanhhoa.gov.vn/vbpq_thanhhoa.nsf/str/471B920A378DBC8C47258E13000D51EC/$file/DT-VBDTPT541646293-6-20261781012315384_anhnh_09-06-2026-23-39-26_signed.pdf) trang 83, STT 5, cùng số hộ và diện tích, ghi “Thôn Quảng Phong”. Sửa tên bị tách nhầm “g Quảng Phong” thành “Quảng Phong”.
- **Đắk Lắk.** Điều 3 [Quyết định 131/2026/QĐ-UBND](https://congbao.daklak.gov.vn/FileCongBao/3045_13871.pdf) có hiệu lực ngày 06/11 xác nhận 1.546 đơn vị, thay mốc dự kiến 1.556. Có 1.332 tên khớp theo xã, loại và tên. Thêm 168 tên có căn cứ ở [phụ lục 1 Quyết định 2545/QĐ-UBND](https://vpubnd.daklak.gov.vn/Documents/Detail/11829) về địa bàn dân tộc thiểu số và miền núi. Phụ lục chuyên đề chỉ chứng minh cách ghi tại thời điểm ban hành. Cần tiếp tục so các tên khác nhau giữa hai quyết định với nghị quyết đặt tên của xã. Giữ nguồn tạm cho 46 dòng, gồm 30 ở Phú Hòa 1 và 2 do phụ lục 131 ghi cả hai nhóm là “Xã Phú Hòa”, 16 ở Tuy Hòa, Bình Kiến, Xuân Thọ, Hòa Hiệp và Hòa Xuân.
- **Tây Ninh.** Đối chiếu cột tên ấp, khu phố theo từng xã, phường của [Quyết định 158/2026/QĐ-UBND](https://congbao.tayninh.gov.vn/index.php/laws/detail/158-2026-QD-UBND-78973/?download=1&id=0), Công báo số 44, từ trang 52. 976 dòng khớp. Ba trường hợp còn chờ là ấp Bến Cầu ở Hòa Hội, khu phố Thọ Phú ở Long An và khu phố Lợi Bình Nhơn ở Khánh Hậu. Phụ lục lần lượt ghi Bền Cầu, Đạo Thạnh và Xuân Cầu. Chưa xác định đây có phải các cặp đổi tên.

Giữ mã xã và tên hiện có khi chỉ khác Unicode, viết hoa, vị trí dấu thanh Hòa/Hoà, Hóa/Hoá, dấu nháy, tiền tố loại hình viết tắt hoặc cách ghi “tổ dân phố số”. Không tự thay tên theo thứ tự dòng. Các tổng theo xã trong [village-counts.csv](../data/units/village-counts.csv) gồm cả địa phương đã có số lượng nhưng còn tên tạm. Chỉ so bằng tổng cấp tỉnh khi đủ mã xã. Nếu mới có một phần thì kiểm tra tổng đã nhập không vượt mốc đã công bố.
