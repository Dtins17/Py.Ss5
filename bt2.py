# (1) PHÂN TÍCH LỖI LOGIC GIÁ TRỊ CỘNG DỒN:
#     - Biến `total_students = 0` đang bị đặt SAI VỊ TRÍ (đặt ở ngoài cùng, trước cả
#       khi hai vòng lặp bắt đầu).
#     - Do nằm ngoài vòng lặp `branch`, giá trị của `total_students` chỉ được khởi
#       tạo về 0 ĐÚNG MỘT LẦN DUY NHẤT khi chương trình bắt đầu chạy. 
#     - Khi chuyển sang chi nhánh tiếp theo, biến này không hề được làm mới (reset),
#       khiến kết quả của chi nhánh sau luôn chứa cả tổng số học viên của các chi
#       nhánh trước đó.
#
# (2) GIẢI THÍCH CHI TIẾT THEO CÁC TEST CASE:
#     - Chi nhánh 1 hiển thị ĐÚNG (83 học viên):
#       Lúc này `total_students` bắt đầu từ 0 -> Cộng dồn các lớp: 0 + 30 + 25 + 28 = 83.
#
#     - Chi nhánh 2 hiển thị SAI (143 học viên thay vì 60):
#       Lúc này `total_students` đang giữ giá trị 83 từ chi nhánh 1.
#       Chương trình tiếp tục cộng dồn các lớp của chi nhánh 2: 83 + 20 + 22 + 18 = 143.
#
#     - Chi nhánh 3 hiển thị SAI (240 học viên thay vì 97):
#       Lúc này `total_students` đang giữ giá trị 143 từ chi nhánh 2.
#       Chương trình tiếp tục cộng dồn các lớp của chi nhánh 3: 143 + 35 + 32 + 30 = 240.
#
# (3) GIẢI PHÁP KHẮC PHỤC:
#     - Phải di chuyển dòng lệnh `total_students = 0` vào BÊN TRONG vòng lặp ngoài
#       (ngay sau lệnh `for branch in range(...)`).
#     - Mục đích: Cứ mỗi khi chương trình bắt đầu duyệt sang một Chi nhánh mới, 
#       biến tổng sẽ ngay lập tức được "reset" về giá trị 0, đảm bảo tính độc lập.

# Nhập số lượng chi nhánh và số lượng lớp học của mỗi chi nhánh từ người dùng
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

# Vòng lặp ngoài: Duyệt qua từng chi nhánh của trung tâm
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
    # SỬA LỖI: Reset biến tổng về 0 cho mỗi chi nhánh riêng biệt
    total_students = 0
    
    # Vòng lặp trong: Duyệt qua từng lớp học của chi nhánh hiện tại để nhập số liệu
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        
        # Cộng dồn số học viên của lớp vào tổng số của chi nhánh hiện tại
        total_students += student_count
        
    # In kết quả thống kê độc lập cho từng chi nhánh sau khi duyệt xong toàn bộ lớp
    print(f"Chi nhánh {branch}: {total_students} học viên")