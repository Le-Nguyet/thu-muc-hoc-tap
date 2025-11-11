# Hàm kiểm tra số nguyên tố
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Nhập dãy N số nguyên dương
N = int(input("Nhập số lượng phần tử N: "))
day = []

for i in range(N):
    so = int(input(f"Nhập số thứ {i+1}: "))
    day.append(so)

# Lọc ra các số nguyên tố trong dãy
nguyen_to = [x for x in day if la_so_nguyen_to(x)]

# In kết quả
print("Các số nguyên tố trong dãy là:", nguyen_to)
