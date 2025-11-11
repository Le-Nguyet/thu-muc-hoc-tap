def tong_le(ds):
    tong = 0
    for x in ds:
        if x % 2 != 0:
            tong += x
    return tong

ds = [1, 2, 3, 4, 5, 6, 7, 9]
print("Tổng số lẻ:", tong_le(ds))
