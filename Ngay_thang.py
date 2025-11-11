# Nhập vào ngày, tháng, năm sinh
ngay = int(input("Nhập ngày sinh: "))
thang = int(input("Nhập tháng sinh: "))
nam = int(input("Nhập năm sinh: "))

# Kiểm tra tính hợp lệ
hop_le = True

# Số ngày tối đa trong từng tháng
if thang < 1 or thang > 12:
    hop_le = False
else:
    # Mặc định số ngày trong tháng
    if thang in [1, 3, 5, 7, 8, 10, 12]:
        max_ngay = 31
    elif thang in [4, 6, 9, 11]:
        max_ngay = 30
    elif thang == 2:
        # Kiểm tra năm nhuận
        if (nam % 4 == 0 and nam % 100 != 0) or (nam % 400 == 0):
            max_ngay = 29
        else:
            max_ngay = 28
    # Kiểm tra ngày hợp lệ
    if ngay < 1 or ngay > max_ngay:
        hop_le = False

# In kết quả
if hop_le:
    print(f"Ngày/tháng/năm {ngay}/{thang}/{nam} hợp lệ.")
else:
    print(f"Ngày/tháng/năm {ngay}/{thang}/{nam} không hợp lệ.")
