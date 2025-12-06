# Chương trình kiểm tra một số tự nhiên là chẵn hay lẻ

# 1. Yêu cầu người dùng nhập vào một số tự nhiên
try:
    so_nhap = int(input("Vui lòng nhập vào một số tự nhiên: "))
except ValueError:
    print("Lỗi: Đầu vào không phải là một số nguyên hợp lệ.")
    # Kết thúc chương trình nếu đầu vào không phải là số
    exit()

# Kiểm tra xem số có phải là số tự nhiên (nguyên dương) không
if so_nhap < 0:
    print("Lỗi: Số nhập vào phải là số tự nhiên (lớn hơn hoặc bằng 0).")
elif so_nhap == 0:
    print(f"Số {so_nhap} là **số chẵn**.")
else:
    # 2. Sử dụng toán tử modulo (%) để kiểm tra
    # Số chẵn là số chia hết cho 2 (phần dư bằng 0)
    # Số lẻ là số chia cho 2 có phần dư khác 0 (phần dư bằng 1)
    
    if so_nhap % 2 == 0:
        print(f"Số {so_nhap} là **số chẵn**.")
    else:
        print(f"Số {so_nhap} là **số lẻ**.")
        