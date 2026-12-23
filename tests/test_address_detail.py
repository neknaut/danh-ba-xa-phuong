import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from vn_text import address_lacks_detail  # noqa: E402


class AddressDetailTest(unittest.TestCase):
    def test_only_unit_or_office_name(self):
        for a in ["xã Trung Giã", "Phường Mạo Khê, Thành phố Quảng Ninh", "P.Kim Long", "Trụ sở xã Ea Kar",
                  "UBND xã Minh Hoá, xã Minh Hoá", "Văn phòng HĐND-UBND xã Tân Hội",
                  "xã Cam An , tỉnh Khánh Hòa, Việt Nam"]:
            self.assertTrue(address_lacks_detail(a, {"khánh hòa"}), a)

    def test_bare_place_names(self):
        self.assertTrue(address_lacks_detail("Xã Con Cuông - Nghệ An", {"nghệ an"}))
        self.assertFalse(address_lacks_detail("Xã Con Cuông - Nghệ An"))

    def test_has_detail(self):
        for a in ["Trụ sở số 02 Lê Lợi, xã Quảng Phú", "Thới Thuận, phường Phước Thới", "Tỉnh lộ 10, xã A",
                  "TDP Đồng Lực, phường Mỹ Lộc", "Khu Hoành Mô - Phường Hoàng Quế"]:
            self.assertFalse(address_lacks_detail(a), a)


if __name__ == "__main__":
    unittest.main()
