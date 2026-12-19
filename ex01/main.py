"""Menu dòng lệnh thẻ thành viên WinMart."""
from the_thanh_vien import add_points, cancel, find_member, make_members, redeem, register


def show_menu():
    """In menu chính."""
    print()
    print("===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")


def main():
    """Lặp menu cho đến khi người dùng chọn thoát."""
    members = make_members()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                points = find_member(members, phone)
                normalized_phone = phone.replace(" ", "").replace(".", "")
                print(f"Thành viên {normalized_phone}: {points} điểm")
            elif choice == "2":
                phone = input("Số điện thoại: ")
                normalized_phone = register(members, phone)
                print(f"Đã đăng ký {normalized_phone}, điểm: 0")
            elif choice == "3":
                phone = input("Số điện thoại: ")
                amount = input("Số tiền hóa đơn: ")
                added, total = add_points(members, phone, amount)
                print(f"Cộng {added} điểm. Tổng: {total} điểm")
            elif choice == "4":
                phone = input("Số điện thoại: ")
                points = input("Số điểm muốn đổi: ")
                remaining = redeem(members, phone, points)
                print(f"Đổi điểm thành công. Còn lại: {remaining} điểm")
            elif choice == "5":
                phone = input("Số điện thoại: ")
                removed_points = cancel(members, phone)
                normalized_phone = phone.replace(" ", "").replace(".", "")
                print(f"Đã hủy thẻ {normalized_phone} ({removed_points} điểm bị hủy)")
            elif choice == "6":
                print(f"Đang có {len(members)} thành viên. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
