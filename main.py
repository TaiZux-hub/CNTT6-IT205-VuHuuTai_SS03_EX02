# =====================================================
# PHÂN TÍCH LỖI HỆ THỐNG GỬI EMAIL THƯỞNG TẾT
# =====================================================

# -----------------------------------------------------
# PHÂN TÍCH LỖI
# -----------------------------------------------------

# Chương trình không bị lỗi cú pháp.
# Vòng lặp vẫn chạy bình thường cho 3 nhân viên.
#
# Tuy nhiên logic điều kiện bị sai.

# -----------------------------------------------------
# TRACE CODE
# -----------------------------------------------------

# Giả sử:
# working_days = 0

# Luồng chạy:

# Bước 1:
# Python kiểm tra:
#
# if working_days == 0
#
# Kết quả:
# True

# => In:
# "CẢNH BÁO: Nhân viên nghỉ cả tháng."

# -----------------------------------------------------

# Nhưng sau đó chương trình KHÔNG dừng.
#
# Python tiếp tục chạy xuống các dòng bên dưới:

# bonus_amount = working_days * 200000
#
# => bonus_amount = 0 * 200000
# => bonus_amount = 0

# Sau đó:
#
# print("Đã gửi Email...")
#
# => Hệ thống vẫn gửi email thưởng 0 VNĐ

# -----------------------------------------------------
# NGUYÊN NHÂN
# -----------------------------------------------------

# Cấu trúc if chỉ quyết định:
# - Có chạy khối lệnh bên trong hay không
#
# Nó KHÔNG tự động dừng vòng lặp.

# Vì vậy:
# Sau khi chạy xong nhánh cảnh báo
# chương trình tiếp tục thực thi các dòng phía dưới.

# -----------------------------------------------------
# VẤN ĐỀ LOGIC
# -----------------------------------------------------

# Khi nhân viên nghỉ cả tháng:
# - Không được tính thưởng
# - Không được gửi email
#
# Hệ thống cần:
# - In cảnh báo
# - Bỏ qua phần còn lại
# - Chuyển ngay sang nhân viên tiếp theo

# =====================================================
# SOURCE CODE ĐÃ SỬA
# =====================================================

print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):

    print("\n--- Đang xử lý nhân viên số",
          employee_number, "---")

    working_days = int(input(
        "Nhập số ngày công trong tháng: "
    ))

    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng.")
        print("Không xét duyệt thưởng.")
        continue
    bonus_amount = working_days * 200000

    print("-> Đã gửi Email: Chúc mừng nhận được",
          bonus_amount,
          "VNĐ tiền thưởng!")
    print("\nĐã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")