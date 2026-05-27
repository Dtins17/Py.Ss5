# A. PHÂN TÍCH INPUT / OUTPUT:
#    - Input:
#      + branch_count (int): Số lượng chi nhánh cần quản lý (do người dùng nhập).
#      + Mỗi chi nhánh mặc định có cố định 2 lớp học.
#      + students (int): Số học viên đi học thực tế của từng lớp.
#    - Output:
#      + Yêu cầu nhập lại nếu rơi vào Bẫy 1 (học viên âm).
#      + Trạng thái đánh giá sĩ số của lớp ngay sau khi nhập dữ liệu hợp lệ.
#
# B. ĐỀ XUẤT GIẢI PHÁP & XỬ LÝ EDGE CASES (BẪY DỮ LIỆU):
#    - Vòng lặp ngoài cùng (Outer Loop): Duyệt qua từng chi nhánh chạy từ 1 đến `branch_count`.
#    - Vòng lặp lồng bên trong (Inner Loop): Cố định chạy qua 2 lớp học (lớp 1 và lớp 2).
#    - Xử lý Bẫy 1 (Sĩ số âm): Đặt lệnh nhập trong một vòng lặp vô hạn `while True`. 
#      Nếu dữ liệu < 0, in thông báo lỗi và không cho thoát ra ngoài, bắt nhập lại.
#      Nếu dữ liệu >= 0, dùng lệnh `break` để thoát khỏi vòng lặp `while True` và đi tiếp.
#    - Xử lý Bẫy 2 & Đánh giá trạng thái: Sau khi thoát `while True` (đã có dữ liệu hợp lệ):
#      + Nếu sinh viên == 0: In "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
#      + Nếu sinh viên >= 20: In "Lớp học ổn định"
#      + Nếu sinh viên < 20 (và chắc chắn > 0 nhờ điều kiện trên): In "Lớp cần được nhắc nhở theo dõi"
#
# C. MÔ TẢ LUỒNG CHƯƠNG TRÌNH (PSEUDOCODE):
# Nhập branch_count
# Vòng lặp b chạy từ 1 đến branch_count:
# Vòng lặp c chạy từ 1 đến 2:
# Vòng lặp vô hạn (Xử lý ép nhập đúng):
# Nhập students
# Nếu students < 0 thì:
# In "Số học viên không hợp lệ. Vui lòng nhập lại."
# Ngược lại thì:
# Thoát vòng lặp vô hạn (break)
# Nếu students == 0 thì:
# In "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
# Nếu students >= 20 thì:
# In "Lớp học ổn định"
# Nếu 0 < students < 20 thì:
# In "Lớp cần được nhắc nhở theo dõi"

# Bước 1: Thu thập số lượng chi nhánh cần hệ thống đánh giá
branch_count = int(input("Nhập số lượng chi nhánh: "))

# Vòng lặp ngoài: Duyệt tuần tự qua từng chi nhánh
for branch_idx in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch_idx}:")
    
    # Vòng lặp trong: Duyệt qua cố định 2 lớp của mỗi chi nhánh theo yêu cầu nghiệp vụ
    for class_idx in range(1, 3):
        
        # Bẫy 1: Sử dụng vòng lặp kiểm soát dữ liệu đầu vào không cho phép giá trị âm
        while True:
            students = int(input(f"Nhập số học viên đi học của lớp {class_idx}: "))
            
            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                # Vòng lặp while True sẽ tiếp tục chạy để ép người dùng nhập lại giá trị đúng
            else:
                # Dữ liệu hợp lệ (>= 0), phá vỡ vòng lặp while để chuyển xuống bước đánh giá
                break
        
        # Bước 2: Đánh giá trạng thái lớp học ngay sau khi dữ liệu hợp lệ được chấp nhận
        # Bẫy 2: Trường hợp đặc biệt khi lớp vắng toàn bộ học viên
        if students == 0:
            print(f"Chi nhánh {branch_idx} - Lớp {class_idx}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        
        # Phân loại trạng thái dựa trên các mốc số lượng sinh viên chuyên cần
        elif students >= 20:
            print(f"Chi nhánh {branch_idx} - Lớp {class_idx}: Lớp học ổn định")
        else:
            print(f"Chi nhánh {branch_idx} - Lớp {class_idx}: Lớp cần được nhắc nhở theo dõi")