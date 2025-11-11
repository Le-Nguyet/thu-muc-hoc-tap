
def kiem_tra_chan_le(n):
    if n % 2 == 0:
        return "Số chẵn"
    else:
        return "Số lẻ"

n = int(input("Nhập số nguyên: "))
print(kiem_tra_chan_le(n))
