a = int(input("Nhập a: "))
b = int(input("Nhập b: "))
c = int(input("Nhập c: "))

max_num = a
if b > max_num:
    max_num = b
if c > max_num:
    max_num = c

print("Số lớn nhất là:", max_num)
