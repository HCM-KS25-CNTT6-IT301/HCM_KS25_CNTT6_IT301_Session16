sdt_ten = input("Nhập số điện thoại cần tìm: ")

danh_ba = [
    {"ten": "Nguyen Van A", "so_dien_thoai": "0123456789"},
    {"ten": "Tran Thi B", "so_dien_thoai": "0987654321"},
    {"ten": "Le Van C", "so_dien_thoai": "0912345678"},
    {"ten": "Pham Thi D", "so_dien_thoai": "0901234567"},
]


# found = False
# for cuoc_goi in danh_ba:
#     if cuoc_goi["so_dien_thoai"] == sdt_ten:
#         print("Tên:", cuoc_goi["ten"])
#         found = True
#         break

# if not found:
#     print(f"số điện thoại {sdt_ten} đang gọi đến")
    
    
new_danh_ba = {
    '012':{"ten": "Nguyen Van A", "so_dien_thoai": "0123456789"},
    '234':{"ten": "Tran Thi B", "so_dien_thoai": "0987654321"},
    '456':{"ten": "Le Van C", "so_dien_thoai": "0912345678"},
    '567':{"ten": "Pham Thi D", "so_dien_thoai": "0901234567"},
}

def hash_table(sdt):
    h = 0
    for char in sdt:
        h = h * 31 + ord(char)
    return h % 10


