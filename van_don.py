"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    # Trường hợp cơ sở: chuỗi rỗng trả về chuỗi rỗng
    if not text:
        return ""

    first_char = text[0]
    rest_cleaned = clean(text[1:])
    if first_char in (" ", "-"):
        return rest_cleaned
    return first_char.upper() + rest_cleaned


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: không còn chữ số nào thì tổng bằng 0
    if not digits:
        return 0

    last_digit = int(digits[-1])
    if double:
        doubled = last_digit * 2
        digit_value = doubled - 9 if doubled > 9 else doubled
    else:
        digit_value = last_digit

    # Phần ghép: cộng giá trị chữ số cuối với tổng phần còn lại (đảo cờ double)
    return digit_value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    if not isinstance(body, str) or len(body) != 9 or not (body.isascii() and body.isdigit()):
        raise ValueError("Cần đúng 9 chữ số")

    # Chữ số cuối sẽ ở vị trí lẻ (không gấp đôi), nên chữ số cuối của 9 số đầu phải gấp đôi
    partial_sum = luhn_sum(body, True)
    return (10 - (partial_sum % 10)) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    if not isinstance(text, str):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    cleaned_code = clean(text)
    if (
        len(cleaned_code) != 12
        or cleaned_code[:2] != "JT"
        or not (cleaned_code[2:].isascii() and cleaned_code[2:].isdigit())
    ):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned_code


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: lô rỗng thì không có mã sai nào
    if not codes:
        return []

    first_raw = codes[0].strip()
    rest_invalid = invalid_codes(codes[1:])
    try:
        normalized_code = normalize(first_raw)
        valid = is_valid(normalized_code)
    except ValueError:
        valid = False

    if not valid:
        return [first_raw] + rest_invalid
    return rest_invalid


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    if any(parcel[0] == code for parcel in parcels):
        raise ValueError(f"Mã {code} đã được nhận")

    clean_name = name.strip() if isinstance(name, str) else ""
    if not clean_name:
        raise ValueError("Người nhận không được để trống")

    new_parcel = [code, clean_name]
    parcels.append(new_parcel)
    return new_parcel
