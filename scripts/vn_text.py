"""Chuẩn hoá chuỗi tiếng Việt để so khớp tên đơn vị hành chính.

Chỉ dùng thư viện chuẩn. Xử lý:
- Unicode NFC
- Kiểu bỏ dấu cũ/mới ("Hoà" / "Hòa", "Thuỵ" / "Thụy")
- Khoảng trắng, chữ hoa/thường
- Tiền tố loại đơn vị ("phường", "xã", "đặc khu")
"""
import re
import unicodedata

# Kiểu cũ (dấu đặt trên nguyên âm cuối) -> kiểu mới (dấu trên nguyên âm chính)
_TONE_STYLE = {
    "oà": "òa", "oá": "óa", "oả": "ỏa", "oã": "õa", "oạ": "ọa",
    "oè": "òe", "oé": "óe", "oẻ": "ỏe", "oẽ": "õe", "oẹ": "ọe",
    "uỳ": "ùy", "uý": "úy", "uỷ": "ủy", "uỹ": "ũy", "uỵ": "ụy",
}
_PREFIXES = ("đặc khu ", "phường ", "xã ")


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s or "")


def norm_name(s: str) -> str:
    """Khoá so khớp cho tên đơn vị: 'Xã Dương Hoà' -> 'dương hòa'."""
    s = nfc(s).strip().lower()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*-\s*", " - ", s)
    s = re.sub(r"[’‘ʼ`]", "'", s)
    for p in _PREFIXES:
        if s.startswith(p):
            s = s[len(p):]
            break
    for old, new in _TONE_STYLE.items():
        s = s.replace(old, new)
    return s
