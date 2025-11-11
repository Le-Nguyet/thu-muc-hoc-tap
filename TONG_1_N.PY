def tong_n(n):
    tong = 0
    for i in range(1, n + 1):
        tong += i
    return tong

n = int(input("Nhập n: "))
print("Tổng =", tong_n(n))
