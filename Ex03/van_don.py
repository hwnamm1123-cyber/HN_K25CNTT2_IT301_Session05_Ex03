"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"],
]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def _is_all_digits_rec(text):
    """Kiểm tra đệ quy xem chuỗi có toàn ký tự chữ số (0-9) hay không."""
    if text == "":
        return True
    if not text[0].isdigit():
        return False
    return _is_all_digits_rec(text[1:])


def _has_code_rec(parcels, code, index=0):
    """Kiểm tra đệ quy xem mã vận đơn đã tồn tại trong danh sách đơn nhận hay chưa."""
    if index >= len(parcels):
        return False
    if parcels[index][0] == code:
        return True
    return _has_code_rec(parcels, code, index + 1)


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    if text == "":
        return ""

    first_char = text[0]
    rest_cleaned = clean(text[1:])

    if first_char in (" ", "-"):
        return rest_cleaned
    return first_char.upper() + rest_cleaned


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    if digits == "":
        return 0

    last_digit = int(digits[-1])
    if double:
        doubled = last_digit * 2
        contribution = doubled - 9 if doubled > 9 else doubled
    else:
        contribution = last_digit

    return contribution + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    if len(body) != 9 or not _is_all_digits_rec(body):
        raise ValueError("Phải nhập đúng 9 chữ số đầu")

    partial_sum = luhn_sum(body, True)
    remainder = partial_sum % 10
    return (10 - remainder) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    cleaned = clean(text)
    if len(cleaned) != 12 or not cleaned.startswith("JT"):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    number_part = cleaned[2:]
    if not _is_all_digits_rec(number_part):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return cleaned


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    digits = code[2:]
    return luhn_sum(digits, False) % 10 == 0


def _is_valid_raw_code(raw_code):
    """Kiểm tra một mã thô có hợp lệ cả về dạng lẫn chữ số kiểm tra hay không."""
    try:
        normalized = normalize(raw_code)
    except ValueError:
        return False
    return is_valid(normalized)


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    if not codes:
        return []

    trimmed_code = codes[0].strip()
    rest_invalid = invalid_codes(codes[1:])

    if not _is_valid_raw_code(trimmed_code):
        return [trimmed_code] + rest_invalid
    return rest_invalid


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    normalized_code = normalize(code_text)

    if not is_valid(normalized_code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    if _has_code_rec(parcels, normalized_code, 0):
        raise ValueError(f"Mã {normalized_code} đã được nhận")

    cleaned_name = name.strip()
    if cleaned_name == "":
        raise ValueError("Người nhận không được để trống")

    parcel = [normalized_code, cleaned_name]
    parcels.append(parcel)
    return parcel