dtb = float(input("Nhập điểm trung bình: "))

if dtb >= 8:
    loai = "Giỏi"
elif dtb >= 6.5:
    loai = "Khá"
elif dtb >= 5:
    loai = "Trung bình"
else:
    loai = "Yếu"

print("Xếp loại:", loai)
