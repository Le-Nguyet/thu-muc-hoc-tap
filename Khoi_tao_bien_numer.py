
# Khởi tạo biến number = biểu thức toán bất kỳ
number = 10 / 2   # bạn có thể thay bằng 5, 7.5, 3 + 2, v.v.

# In ra giá trị và kiểu dữ liệu của biến
print("Giá trị của number:", number)
print("Kiểu dữ liệu của number:", type(number))

# Kiểm tra kiểu dữ liệu và in thông báo phù hợp
if isinstance(number, int):
    print("Kết quả bạn có được là số nguyên.")
elif isinstance(number, float):
    print("Kết quả bạn có được là số thực.")
else:
    print("Kết quả không phải là số nguyên hoặc số thực.")
