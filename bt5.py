
# A. PHÂN TÍCH INPUT / OUTPUT:
#    - Input:
#      + choice (int): Lựa chọn chức năng từ menu (1, 2, hoặc 3).
#      + branch_count (int): Số lượng chi nhánh cần nhập liệu.
#      + class_count (int): Số lượng lớp học của mỗi chi nhánh.
#      + students (int): Sĩ số học viên thực tế của từng lớp học.
#    - Output:
#      + Giao diện menu CLI tương tác liên tục cho đến khi chọn 3.
#      + Báo cáo thống kê chi tiết cho từng chi nhánh ngay sau khi nhập xong.
#      + Xác định chi nhánh có tổng học viên lớn nhất (Max Branch).
#      + Danh sách các lớp có nguy cơ thấp (Sĩ số < 10 học viên) hoặc thông báo an toàn.
#
# B. ĐỀ XUẤT GIẢI PHÁP & XỬ LÝ EDGE CASES (BẪY DỮ LIỆU):
#    - Quản lý Menu chính: Dùng vòng lặp `while True` để giữ chương trình chạy liên tục.
#    - Bẫy 2 (Lựa chọn menu không hợp lệ): Nếu `choice` không nằm trong [1, 2, 3], 
#      in thông báo lỗi và bắt chọn lại mà không làm sập chương trình.
#    - Bẫy 1 (Sĩ số âm): Dùng vòng lặp `while True` lồng tại bước nhập sĩ số lớp, 
#      nếu giá trị < 0 thì yêu cầu nhập lại ngay lập tức.
#    - Thuật toán Tìm Chi nhánh lớn nhất (Max): Khởi tạo hai biến `max_students = -1` 
#      và `max_branch_name = ""`. Duyệt qua chi nhánh nào có tổng lớn hơn `max_students` 
#      thì cập nhật lại bộ đôi biến này.
#    - Bẫy 3 (Danh sách lớp < 10): Sử dụng một chuỗi `low_attendance_report` hoặc một 
#      biến cờ hiệu (flag) `has_low_class = False` để lưu thông tin. Nếu kết thúc 
#      nhập liệu mà cờ vẫn là `False`, in thông báo hệ thống an toàn rõ ràng.
#
# C. MÔ TẢ LUỒNG CHƯƠNG TRÌNH (PSEUDOCODE):
# Vòng lặp vô hạn hệ thống:
# Hiển thị MENU (1. Nhập liệu & Báo cáo, 2. Hướng dẫn, 3. Thoát)
# Nhập choice
# Nếu choice == 3 -> In "Thoát chương trình", dừng vòng lặp (break).
# Nếu choice == 2 -> In tài liệu hướng dẫn ngắn gọn.
# Nếu choice == 1 -> Tiến hành module thống kê:
# Nhập branch_count, class_count
# Đặt max_students = -1, max_branch_name = ""
# Đặt low_attendance_report = "", has_low_class = False
# Vòng lặp b từ 1 đến branch_count:
# Đặt branch_total = 0
# Vòng lặp c từ 1 đến class_count:
# Vòng lặp vô hạn ép nhập đúng:
# Nhập students
# Nếu students >= 0 -> Thoát vòng lặp ép nhập (break)
# In lỗi "Sĩ số không được âm"
# Cộng dồn branch_total += students
# Nếu students < 10:
# Cập nhật low_attendance_report += thông tin lớp
# Đặt has_low_class = True
# In tổng số học viên của chi nhánh b
# Nếu branch_total > max_students:
# Cập nhật max_students = branch_total, max_branch_name = Chi nhánh b
# In Chi nhánh cao nhất (max_branch_name)
# Nếu has_low_class == True -> In danh sách lớp < 10
# Ngược lại -> In thông báo "Không có lớp nào dưới 10 học viên"
# Ngược lại (choice không hợp lệ) -> In "Lựa chọn không hợp lệ", quay lại menu.

while True:
    # Hiển thị giao diện dòng lệnh CLI Menu chính
    print("\n" + "="*10 + " MENU MANAGEMENT SYSTEM " + "="*10)
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    print("="*44)
    
    # Tiếp nhận phản hồi tính năng từ người vận hành
    choice = input("Nhập lựa chọn của bạn (1-3): ")
    
    # Bẫy 2: Kiểm tra tính hợp lệ của việc lựa chọn Menu
    if not choice.isdigit() or int(choice) not in [1, 2, 3]:
        print("Lựa chọn menu không hợp lệ. Vui lòng nhập lại các lựa chọn từ 1 đến 3.")
        continue # Quay trở lại đầu vòng lặp để hiển thị lại Menu

    choice = int(choice)

    # CHỨC NĂNG 3: Thoát khỏi hệ thống quản lý
    if choice == 3:
        print("Thoát chương trình thành công. Hẹn gặp lại!")
        break # Bẻ gãy vòng lặp vô hạn, chấm dứt phần mềm
        
    # CHỨC NĂNG 2: Hiển thị cẩm nang hướng dẫn sử dụng nhanh
    elif choice == 2:
        print("\n--- HƯỚNG DẪN SỬ DỤNG HỆ THỐNG ---")
        print("* Bước 1: Chọn chức năng 1 tại màn hình Menu chính.")
        print("* Bước 2: Khai báo số lượng chi nhánh và số lớp học tương ứng.")
        print("* Bước 3: Nhập sĩ số học viên (Lưu ý: Sĩ số bắt buộc phải là số nguyên dương).")
        print("* Quy tắc: Hệ thống sẽ tự động tìm chi nhánh lớn nhất và cảnh báo các lớp < 10 học viên.")
        print("-" * 34)
        input("Nhấn Enter để quay lại Menu chính...")
        
    # CHỨC NĂNG 1: Phân hệ lõi - Nhập liệu, tính toán, và xuất báo cáo doanh nghiệp
    elif choice == 1:
        print("\n--- PHÂN HỆ KHAI BÁO DỮ LIỆU HỌC VIÊN ---")
        branch_count = int(input("Nhập số lượng chi nhánh: "))
        class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))
        
        # Cấu trúc lưu trữ phục vụ thuật toán tìm Max và lọc dữ liệu (Filter)
        max_students = -1
        max_branch_name = ""
        
        # Biến cờ hiệu và chuỗi tổng hợp báo cáo các lớp có sĩ số yếu (< 10)
        has_low_class = False
        low_attendance_report = ""
        
        # Vòng lặp cấp 1: Quét qua danh sách các Chi nhánh
        for branch_idx in range(1, branch_count + 1):
            print(f"\n>> Khai báo số liệu cho Chi nhánh {branch_idx}:")
            branch_total = 0  # Đặt lại tổng số học viên về 0 cho mỗi chi nhánh riêng biệt
            
            # Vòng lặp cấp 2: Quét qua danh sách các Lớp học thuộc chi nhánh hiện tại
            for class_idx in range(1, class_count + 1):
                
                # Bẫy 1: Chặn đứng và xử lý ép buộc nhập đúng nếu sĩ số học viên bị âm
                while True:
                    students = int(input(f"   Nhập số học viên lớp {class_idx}: "))
                    if students < 0:
                        print("   [Lỗi] Số học viên không hợp lệ. Vui lòng nhập lại số dương!")
                    else:
                        break # Dữ liệu đã sạch, thoát vòng lặp kiểm tra
                
                # Tiến hành tích lũy sĩ số vào tổng của chi nhánh
                branch_total += students
                
                # Thuật toán lọc (Filter): Kiểm tra và ghi nhận các lớp dưới 10 học viên
                if students < 10:
                    has_low_class = True
                    low_attendance_report += f"   - Chi nhánh {branch_idx}, Lớp {class_idx}: có {students} học viên\n"
            
            # In kết quả tổng hợp cục bộ của chi nhánh ngay sau khi nhập xong các lớp
            print(f"-> Tổng số học viên của Chi nhánh {branch_idx} là: {branch_total} học viên")
            
            # Thuật toán so sánh tìm giá trị Cực đại (Max Optimization)
            if branch_total > max_students:
                max_students = branch_total
                max_branch_name = f"Chi nhánh {branch_idx}"
                
        # --- BÁO CÁO TỔNG HỢP SAU KHI KẾT THÚC TIẾN TRÌNH NHẬP LIỆU ---
        print("\n" + "="*10 + " BÁO CÁO THỐNG KÊ TOÀN HỆ THỐNG " + "="*10)
        print(f"1. Chi nhánh có tổng số học viên cao nhất: {max_branch_name} ({max_students} học viên)")
        
        # Bẫy 3: Kết xuất báo cáo phân loại các lớp sĩ số thấp
        print("2. Danh sách các lớp có sĩ số dưới 10 học viên:")
        if has_low_class:
            print(low_attendance_report.rstrip())
        else:
            print("   -> Hiện tại toàn bộ các lớp đều đạt chỉ tiêu an toàn (Không có lớp nào dưới 10 học viên).")
        print("="*52)
        
        input("\nNhấn Enter để quay về Menu điều khiển...")