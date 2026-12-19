"""Nghiệp vụ thẻ thành viên WinMart."""


def normalize_phone(text):
    """Có sẵn: bỏ khoảng trắng và dấu chấm."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn: dữ liệu mẫu số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


def check_phone(phone):
    """Kiểm tra số điện thoại đã chuẩn hóa."""
    if len(phone) != 10 or phone[0] != "0" or not all("0" <= digit <= "9" for digit in phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def find_member(members, text):
    """Trả điểm thành viên theo số điện thoại."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    return members[phone]


def register(members, text):
    """Đăng ký thẻ mới và trả số điện thoại đã chuẩn hóa."""
    phone = check_phone(normalize_phone(text))
    if phone in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[phone] = 0
    return phone


def add_points(members, text, amount_text):
    """Tích điểm theo hóa đơn và trả (điểm cộng, tổng điểm)."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    amount = amount_text.strip()
    if not amount or not all("0" <= digit <= "9" for digit in amount) or int(amount) < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
    added = int(amount) // 1000
    members[phone] += added
    return added, members[phone]


def redeem(members, text, points_text):
    """Đổi điểm và trả số điểm còn lại."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    points = points_text.strip()
    if not points or not all("0" <= digit <= "9" for digit in points) or int(points) <= 0:
        raise ValueError("Số điểm đổi phải là số nguyên dương")
    points = int(points)
    if points > members[phone]:
        raise ValueError(f"Không đủ điểm (hiện có {members[phone]})")
    members[phone] -= points
    return members[phone]


def cancel(members, text):
    """Hủy thẻ và trả số điểm đã bị hủy."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    return members.pop(phone)
