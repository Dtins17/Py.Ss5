# 1. Quản lý luồng lặp chính:
#    - Dùng loop `for i in range(num_employees)` để duyệt qua từng nhân viên dựa trên số lượng nhập vào.

# 2. Xử lý validation (Kiểm tra dữ liệu hợp lệ - Mục 4.3):
#    - Điều kiện lỗi: days < 0 hoặc days > 22.
#    - Nếu lỗi: In "Dữ liệu không hợp lệ" và dùng `continue` để bỏ qua các bước phía sau,
#      chuyển ngay sang lượt nhập của nhân viên tiếp theo.

# 3. Kiểm tra nghỉ toàn bộ tháng (Mục 4.4):
#    - Nếu days == 0: In "Nhân viên nghỉ toàn bộ tháng". 
#    - Lưu ý: Vì days == 0 hợp lệ (nằm trong khoảng 0 -> 22) nên không dùng `continue` ở đây, 
#      nhưng cũng không cần in dấu * hay xét mức độ chuyên cần. 
#      Ta sẽ dùng cấu trúc if-elif-else để phân tách luồng này.

# 4. Thuật toán Nested Loop in biểu đồ dấu * (Mục 4.5):
#    - Yêu cầu bắt buộc dùng vòng lặp lồng nhau (nested loop) thay vì dùng toán tử nhân chuỗi (`*` * days).
#    - Vòng ngoài: Xử lý thông tin từng nhân viên.
#    - Vòng trong: Chạy từ 1 đến `days` để print từng dấu `*` trên cùng một dòng bằng cách dùng `end=""`.
#    - Sau khi kết thúc vòng lặp trong, dùng một lệnh `print()` rỗng để xuống dòng.

# 5. Phân loại mức độ làm việc (Mục 4.6):
#    - days >= 18: "Làm việc chăm chỉ"
#    - days < 10 (và phải > 0): "Làm việc ít"
#    - Còn lại (từ 10 đến 17): "Làm việc bình thường"

# 4.1. Nhập số lượng nhân viên cần kiểm tra
num_employees = int(input("Nhập số lượng nhân viên: "))

# Vòng lặp chính duyệt qua từng nhân viên
for i in range(num_employees):
    # Khởi tạo dòng trống để phân tách các lượt nhập cho giống mẫu output
    print() 
    
    # 4.2. Nhập thông tin chi tiết của từng nhân viên
    name = input("Nhập tên nhân viên: ")
    days = int(input("Nhập số ngày làm: "))
    
    # 4.3. Kiểm tra dữ liệu hợp lệ
    if days < 0 or days > 22:
        print("Dữ liệu không hợp lệ")
        continue # Bỏ qua các bước dưới, nhảy sang nhân viên tiếp theo
        
    # 4.4. Kiểm tra nhân viên nghỉ toàn bộ tháng
    if days == 0:
        print(f"Nhân viên nghỉ toàn bộ tháng")
        
    # Xử lý cho các trường hợp có số ngày làm việc hợp lệ (> 0)
    else:
        # 4.5. Hiển thị biểu đồ ngày làm việc bằng Nested Loop
        # In tên nhân viên trước
        print(f"{name}: ", end="")
        
        # Vòng lặp trong (Nested loop) để in ra số lượng dấu * tương ứng với số ngày làm
        for j in range(days):
            print("*", end="")
        print() # Xuống dòng sau khi in xong chuỗi dấu *
        
        # 4.6. Thống kê và đánh giá mức độ làm việc
        if days >= 18:
            print("Làm việc chăm chỉ")
        elif days < 10:
            print("Làm việc ít")
        else:
            print("Làm việc bình thường")