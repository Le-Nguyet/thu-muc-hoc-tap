
def giai_thua(n):
    kq = 1
    for i in range(1, n+1):
        kq *= i
    return kq

so = int(input("Nhập số: "))
print(f"Giai thừa của {so} là {giai_thua(so)}")
