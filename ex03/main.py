"""Menu dòng lệnh đơn thuốc An Khang."""
from don_thuoc import add_order, cancel_order, make_book, orders_of, top_medicine


def show_menu():
    """In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Lặp menu đến khi người dùng chọn thoát."""
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                items = input("Thuốc: ")
                order_id = add_order(book, phone, items)
                print(f"Đã tạo đơn {order_id}.")
            elif choice == "2":
                phone = input("Số điện thoại: ")
                print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                sub_choice = input("Chọn: ").strip()
                if sub_choice == "1":
                    order_ids = orders_of(book, phone)
                    print(f"Các đơn: {', '.join(order_ids)}")
                elif sub_choice == "2":
                    code, quantity = top_medicine(book, phone)
                    print(f"Mua nhiều nhất: {code} ({quantity})")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "3":
                order_id = input("Mã đơn: ")
                phone = cancel_order(book, order_id)
                print(f"Đã hủy đơn của khách {phone}.")
            elif choice == "4":
                print(f"Đang lưu {len(book['orders'])} đơn. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
