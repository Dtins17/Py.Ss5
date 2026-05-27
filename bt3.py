# A. PHÂN TÍCH INPUT / OUTPUT:
#    - Input:
#      + total_rooms (int): Số lượng phòng học cần kiểm tra.
#      + rows (int): Số hàng ghế của phòng học hiện tại.
#      + seats_per_row (int): Số ghế trên mỗi hàng của phòng học hiện tại.
#    - Output:
#      + Thông báo lỗi cụ thể nếu rơi vào các Edge Cases (Bẫy dữ liệu).
#      + Sơ đồ hình chữ nhật bằng các ký tự '*' đại diện cho chỗ ngồi của phòng hợp lệ.
#
# B. ĐỀ XUẤT GIẢI PHÁP & XỬ LÝ EDGE CASES:
#    - Bẫy 1: `total_rooms <= 0` -> In lỗi -> Dừng toàn bộ chương trình ngay lập tức (Dùng exit() hoặc cấu trúc điều kiện).
#    - Bẫy 2: `rows <= 0` hoặc `seats_per_row <= 0` -> In lỗi -> Bỏ qua phòng hiện tại, chuyển sang phòng kế tiếp (Dùng `continue`).
#    - Bẫy 3: `rows > 10` hoặc `seats_per_row > 10` -> In lỗi -> Ngắt vòng lặp kiểm tra ngay lập tức (Dùng `break`).
#
# C. MÔ TẢ LUỒNG CHƯƠNG TRÌNH (PSEUDOCODE):
#    Nhập total_rooms
#    Nếu total_rooms <= 0:
#        In "Số lượng phòng học không hợp lệ" và Kết thúc.
#    Vòng lặp i chạy từ 1 đến total_rooms:
#        Nhập rows, seats_per_row cho Phòng i
#        Nếu rows <= 0 hoặc seats_per_row <= 0:
#            In "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
#            Chuyển sang lượt lặp i tiếp theo (continue)
#        Nếu rows > 10 hoặc seats_per_row > 10:
#            In "Phòng quá lớn. Dừng nhập dữ liệu"
#            Thoát khỏi vòng lặp lớn (break)
#        In sơ đồ phòng học:
#            Vòng lặp r chạy từ 1 đến rows:
#                Vòng lặp s chạy từ 1 đến seats_per_row:
#                    In ký tự '*' không xuống dòng
#                In dòng trống để xuống hàng

# Bước 1: Nhập và kiểm tra số lượng phòng học (Bẫy 1)
total_rooms = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if total_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
    # Chương trình kết thúc tại đây nếu số lượng phòng không hợp lệ
else:
    # Vòng lặp ngoài cùng: Duyệt qua từng phòng học theo số lượng đã nhập
    for room_idx in range(1, total_rooms + 1):
        print(f"\n--- Cấu hình cho Phòng học thứ {room_idx} ---")
        
        # Nhập thông tin cấu trúc hàng và ghế của phòng hiện tại
        rows = int(input(f"Nhập số hàng ghế của phòng {room_idx}: "))
        seats_per_row = int(input(f"Nhập số ghế trên mỗi hàng của phòng {room_idx}: "))
        
        # Bẫy 2: Kiểm tra dữ liệu không hợp lệ (nhỏ hơn hoặc bằng 0)
        if rows <= 0 or seats_per_row <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue  # Bỏ qua phần in sơ đồ, nhảy sang phòng tiếp theo ngay lập tức
            
        # Bẫy 3: Kiểm tra phòng quá lớn (vượt quá kích thước 10x10)
        if rows > 10 or seats_per_row > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break  # Bẻ gãy vòng lặp lớn, dừng toàn bộ tiến trình kiểm tra các phòng sau
            
        # Xử lý Logic in sơ đồ phòng học hợp lệ bằng Vòng lặp lồng nhau (Nested Loop)
        print(f"Sơ đồ chỗ ngồi Phòng {room_idx} ({rows}x{seats_per_row}):")
        
        for r in range(rows):           
            for s in range(seats_per_row):
                print("*", end="")      
            print()                     