# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
#
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# Input:
# - Lựa chọn người dùng (int)
# - Nhập mã đơn hàng (string)
# Output:
# 
# Đề xuất giải pháp: Cách sử dụng các hàm, phương thức hợp lệ, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
#
# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
#
# (2) Triển khai code
#
# Viết source code Python hoàn chỉnh.
#
# Xử lý các Edge cases đã nêu ở trên.
#
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment. Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.

order_list = ["GE001", "GE002", "GE003"]

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
          ''')
    choice = int(input("> Lựa chọn của người dùng: "))
    print()
    match choice:
        case 1:
            print("Các đơn hàng hiện tại:")
            for index, order in enumerate(order_list):
                print(f"{index}. {order}")
        case 2:
            new_order = input("Nhập mã đơn hàng mới: ")
            new_order_stand = new_order.strip().upper()
            order_list.append(new_order_stand)
        case 3:
            order_id_delete = input("Nhập vào mã đơn hàng cần xóa: ")
            order_id_delete_stand = order_id_delete.strip().upper()
            for index, value in enumerate(order_list):
                if(value == order_id_delete):
                    order_list.pop(index)
                else: 
                    print("Không tìm thấy mã đơn hàng cần xóa: ")
                    break
        case 4:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ vui lòng chọn lại")

