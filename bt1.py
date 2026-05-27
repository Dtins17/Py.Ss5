# (1) PHÂN TÍCH LỖI TỪ CƠ CHẾ VÒNG LẶP LỒNG NHAU (NESTED LOOP):
#     - Mã nguồn cũ (Legacy Code) đang đặt `for month ...` ở vòng lặp ngoài 
#       và `for branch ...` ở vòng lặp trong.
#     - Quy luật hoạt động: Với mỗi MỘT lượt chạy của vòng lặp ngoài, vòng lặp 
#       trong sẽ phải chạy HẾT toàn bộ số lượt của nó.
#     - Do đó, khi `month = 1` (Tháng 1), chương trình sẽ quét qua toàn bộ các 
#       chi nhánh từ 1 đến N rồi mới tăng `month` lên 2. Điều này dẫn tới việc 
#       dữ liệu bị xáo trộn theo dòng thời gian của các chi nhánh, thay vì gom 
#       cụm theo từng đơn vị kinh doanh độc lập.
#
# (2) ĐỀ XUẤT CẤU TRÚC ĐÚNG THEO YÊU CẦU NGHIỆP VỤ:
#     - Vòng lặp ngoài (Outer Loop): BẮT BUỘC duyệt theo CHI NHÁNH (`branch`).
#       Mục đích: Giữ cố định một chi nhánh cho đến khi thu thập đủ báo cáo của nó.
#     - Vòng lặp trong (Inner Loop): BẮT BUỘC duyệt theo THÁNG (`month`).
#       Mục đích: Với mỗi chi nhánh đang được giữ cố định ở vòng ngoài, ta sẽ 
#       lần lượt nhập và lưu doanh thu từ Tháng 1 đến Tháng 3.
#
# => Kết quả: Dữ liệu đầu ra sẽ tự động gom cụm tuần tự: Chi nhánh 1 (Tháng 1 -> 3),
#    sau đó mới chuyển qua Chi nhánh 2 (Tháng 1 -> 3), chuẩn hóa cấu trúc báo cáo.

# Nhập số lượng chi nhánh từ phía người dùng
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3  # Cố định quản lý trong 3 tháng gần nhất theo nghiệp vụ

# Khởi tạo chuỗi rỗng để lưu trữ văn bản báo cáo kết quả
result = ""

# HOÁN ĐỔI VỊ TRÍ VÒNG LẶP: Đưa vòng lặp chi nhánh ra ngoài để gom cụm dữ liệu
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        # Yêu cầu người dùng nhập doanh thu của tháng thuộc chi nhánh hiện tại
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )
        
        # Nối chuỗi định dạng kết quả vào biến tổng hợp, tự động xuống dòng (\n)
        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"

# Hiển thị báo cáo doanh thu chuẩn hóa ra màn hình Console
print("\n-------------- Kết quả --------------")
print(result)