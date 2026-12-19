# Phân tích

Nhập số điện thoại, dòng thuốc hoặc mã đơn; tạo trả mã, tra trả danh sách/thuốc mua nhiều nhất, hủy xóa đơn. Đơn sai không tăng mã; thuốc hòa chọn món xuất hiện trước. Tra khách bằng dict trung bình O(1), duyệt list là O(n).

Mẫu ban đầu và sau truy vấn/lỗi: `orders={DT0001:(0912345678,PARA2/VITC1), DT0002:(0987654321,AMOX1), DT0003:(0912345678,VITC3)}`; `by_phone={0912345678:[DT0001,DT0003], 0987654321:[DT0002]}`. Thêm DT0004 thì nhóm 0987654321 thành `[DT0002,DT0004]`; hủy DT0001 thì xóa khỏi `orders`, nhóm 0912345678 còn `[DT0003]`.
