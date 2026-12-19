"""Nghiệp vụ gom đơn thuốc theo khách cho Nhà thuốc An Khang."""

import re


def make_book():
    """Có sẵn: tạo sổ gồm ba đơn mẫu của hai khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (
        ("0912345678", "PARA x2, VITC x1"),
        ("0987654321", "AMOX x1"),
        ("0912345678", "VITC x3"),
    ):
        add_order(book, phone, items)
    return book


def _check_phone(phone_text):
    """Chuẩn hóa khoảng trắng và kiểm tra số điện thoại."""
    phone = "".join(phone_text.split())
    if len(phone) != 10 or phone[0] != "0" or not all("0" <= digit <= "9" for digit in phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def parse_items(text):
    """Đọc danh sách (mã thuốc, số lượng) và kiểm tra dòng lặp/sai dạng."""
    items = []
    seen = set()
    for part in text.split(","):
        line = part.strip()
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s+[xX]\s*([0-9]+)", line)
        if match is None:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")
        code = match.group(1).upper()
        quantity = int(match.group(2))
        if quantity < 1 or quantity > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")
        seen.add(code)
        items.append((code, quantity))
    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn sau khi đã kiểm tra khách và toàn bộ dòng thuốc."""
    phone = _check_phone(phone_text)
    items = parse_items(items_text)
    order_id = f"DT{book['next']:04d}"
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    book["next"] += 1
    return order_id


def orders_of(book, phone_text):
    """Trả mã đơn của khách theo thứ tự tạo."""
    phone = _check_phone(phone_text)
    order_ids = book["by_phone"].get(phone, [])
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """Trả thuốc mua nhiều nhất; khi hòa, chọn thuốc xuất hiện trước."""
    phone = _check_phone(phone_text)
    order_ids = orders_of(book, phone)
    totals = {}
    for order_id in order_ids:
        for code, quantity in book["orders"][order_id]["items"]:
            totals[code] = totals.get(code, 0) + quantity
    best_code = max(totals, key=totals.get)
    return best_code, totals[best_code]


def cancel_order(book, order_text):
    """Hủy đơn và trả số điện thoại của khách."""
    order_id = order_text.strip().upper()
    order = book["orders"].get(order_id)
    if order is None:
        raise ValueError(f"Không có đơn {order_id}")
    phone = order["phone"]
    del book["orders"][order_id]
    book["by_phone"][phone].remove(order_id)
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]
    return phone
